import json, tempfile, unittest, zipfile
from pathlib import Path
from prototype.importer import migrate, normalize

class Pilot(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path=Path(tmp.name)/'example.zip'
        self.db={}
        self.base='https://example.substack.com'
    def run_zip(self,body='One',slug='first'):
        with zipfile.ZipFile(self.path,'w') as z:
            z.writestr('posts.csv',f'post_id,title,is_published,audience,post_date\n1.{slug},"One, two",true,everyone,2026-11-01\n2.secret,Private,true,only_paid,2026-11-02\n3.extra,Other,false,everyone,\n4.unknown,Unknown,true,,\n5.absent,Absent,true,everyone,\n')
            z.writestr('posts/1.'+slug+'.html','<p>'+body+'</p>')
            for k in ['2.secret','3.extra','4.unknown']:
                z.writestr('posts/'+k+'.html','private data')
            z.writestr('subscribers.csv','private data')
        return migrate(self.path,self.base,self.db)
    def test_privacy(self):
        self.assertEqual(self.run_zip()['excluded_or_missing'],4)
        self.assertNotIn('private data',json.dumps(self.db))
        self.assertEqual(next(iter(self.db.values()))['status'],'private_review')
    def test_repeat(self):
        self.run_zip()
        self.assertEqual(self.run_zip()['unchanged'],1)
    def test_update(self):
        self.run_zip()
        before=json.dumps(self.db)
        self.assertEqual(self.run_zip('Changed','renamed')['conflict_review'],1)
        self.assertEqual(before,json.dumps(self.db))
    def test_rss_zip(self):
        self.run_zip()
        self.path.write_text('<rss><channel><item><title>Title</title><link>https://example.substack.com/p/first?x=1</link><encoded>New</encoded></item></channel></rss>')
        self.assertEqual(migrate(self.path,self.base,self.db)['conflict_review'],1)
        self.assertEqual(len(self.db),1)
    def test_format(self):
        blocks,flags=normalize('<h2>A</h2><script>bad</script><a href="javascript:bad">safe</a><img src="/ok" onerror="bad"><iframe src="bad"></iframe>',self.base)
        self.assertEqual(blocks[0]['type'],'h2')
        self.assertEqual(blocks[-1]['src'],self.base+'/ok')
        self.assertNotIn('bad',json.dumps(blocks))
        self.assertEqual(flags['removed_iframe'],1)
    def test_missing_content(self):
        self.path.write_text('<rss><channel><item><title>Teaser</title><link>https://example.substack.com/p/first</link><description>Preview</description></item></channel></rss>')
        self.assertEqual(migrate(self.path,self.base,self.db)['incomplete_or_wrong_source'],1)
