"""Offline migration experiment. Outputs review drafts only. Never fetches remote media."""
import argparse, csv, hashlib, io, json, os, re, tempfile, zipfile
from pathlib import Path
from urllib.parse import urlsplit, urljoin
from email.utils import parsedate_to_datetime
from collections import Counter
from defusedxml import ElementTree as ET
from bs4 import BeautifulSoup, Comment, NavigableString

LIMIT = 32 * 1024 * 1024
ALLOWED = set('p h1 h2 h3 h4 h5 h6 em strong b i mark blockquote ul ol li a img figure figcaption hr br pre code'.split())

def safe(value, base):
    if not value:
        return ''
    try:
        s = urljoin(base, value.strip())
        p = urlsplit(s)
        if p.scheme == 'https' and p.hostname and not p.username and not re.search(r'[\s\\]', s):
            return s
    except ValueError:
        pass
    return ''

def normalize(raw, url):
    soup = BeautifulSoup(raw, 'html.parser')
    flags = Counter()
    def walk(node):
        if isinstance(node, Comment):
            return []
        if isinstance(node, NavigableString):
            return [str(node)]
        tag = node.name
        if tag in {'script','style','button','form','input','iframe','embed','object','svg','audio','video','noscript'}:
            flags['removed_'+tag] += 1
            return []
        if tag == 'img':
            src = safe(node.get('src'), url)
            if not src:
                flags['missing_image'] += 1
                return []
            flags['image_reference'] += 1
            if not node.get('alt'):
                flags['missing_alt'] += 1
            return [dict(type='img', src=src, alt=node.get('alt',''))]
        children = [x for child in node.children for x in walk(child)]
        if tag not in ALLOWED:
            if tag not in ('[document]','span','div','picture','source'):
                flags['flattened_'+tag] += 1
            return children
        item = dict(type=tag, children=children)
        if tag == 'a':
            item['href'] = safe(node.get('href'), url)
            if not item['href']:
                flags['dropped_link'] += 1
                return children
        return [item]
    return walk(soup), dict(flags)

def records(path, base):
    if path.stat().st_size > LIMIT:
        raise ValueError('Input exceeds the 32 MiB pilot limit')
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            if len(names)>3000 or len(set(names))!=len(names) or sum(i.file_size for i in z.infolist())>LIMIT:
                raise ValueError('Oversized archive or duplicate paths')
            # Read only the index and explicitly matched post files. Never extract.
            index = csv.DictReader(io.StringIO(z.read('posts.csv').decode('utf-8-sig')))
            for row in index:
                pid = row.get('post_id') or ''
                if not re.fullmatch(r'[a-zA-Z0-9._-]+',pid):
                    yield None
                    continue
                key = 'posts/'+pid+'.html'
                if key not in names:
                    yield None
                    continue
                if (row.get('audience') or '').strip().lower() not in ('everyone','public') or (row.get('is_published') or '').strip().lower() not in ('true','1'):
                    yield None
                    continue
                slug = pid.split('.',1)[-1]
                url = safe(row.get('canonical_url') or row.get('url') or ('/p/'+slug if '.' in pid else ''), base)
                yield (pid.split('.')[0],url,row.get('title'),row.get('post_date'),z.read(key).decode('utf-8-sig'))
    else:
        root = ET.parse(path, forbid_dtd=True).getroot()
        items = root.findall('./channel/item')
        if not items:
            raise ValueError('Expected RSS 2.0 items or an export ZIP')
        for item in items:
            date = item.findtext('pubDate')
            try:
                date = parsedate_to_datetime(date).isoformat()
            except (ValueError,TypeError,OverflowError):
                date = ''
            url = safe(item.findtext('link'),base)
            yield (url,url,item.findtext('title'),date,item.findtext('{*}encoded'))

def migrate(path, base, db):
    if not safe(base,'') or urlsplit(base).path not in ('','/'):
        raise ValueError('Supply the publication HTTPS origin')
    base = base.rstrip('/')
    stats = Counter()
    for row in records(path,base):
        stats['seen'] += 1
        if not row:
            stats['excluded_or_missing'] += 1
            continue
        pid,url,title,date,html = row
        if not pid or not title or not html or not url or urlsplit(url).netloc!=urlsplit(base).netloc:
            stats['incomplete_or_wrong_source'] += 1
            continue
        url = url.split('?')[0].split('#')[0].rstrip('/')
        key = base+'#'+pid if pid.isdigit() else url
        blocks, flags = normalize(html,url)
        draft = dict(source=url,title=title,date=date,blocks=blocks,flags=flags,status='private_review',audience='unverified' if not zipfile.is_zipfile(path) else 'public_in_export')
        if not date:
            flags['missing_date']=1
        signature = hashlib.sha256(json.dumps(draft,sort_keys=True).encode()).hexdigest()
        previous = db.get(key) or next((v for v in db.values() if v['source']==url),None)
        if previous:
            stats['unchanged' if previous['hash']==signature else 'conflict_review'] += 1
            continue
        db[key] = dict(**draft,hash=signature)
        stats['new'] += 1
        stats.update(flags)
    return dict(stats)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('file',type=Path)
    parser.add_argument('--origin',required=True)
    parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    target=args.out
    db=json.loads(target.read_text()) if target and target.exists() else {}
    report=migrate(args.file,args.origin,db)
    if target:
        if target.suffix!='.json' or target.resolve()==args.file.resolve():
            raise ValueError('Use a separate private JSON file')
        target.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
        with tempfile.NamedTemporaryFile(mode='w',dir=target.parent,delete=False) as tmp:
            json.dump(db,tmp,ensure_ascii=False)
        os.replace(tmp.name,target)
    print(json.dumps(report,indent=2))
    if not target:
        print('In-memory repeat',migrate(args.file,args.origin,db))
