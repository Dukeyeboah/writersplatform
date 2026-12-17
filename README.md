# Writers Platform · Sprint 01

**Decision for Duke and Judith** Start with a guided archive migration and an exceptional writing experience. Offer one working publication on the writer’s own domain. Keep newsletter distribution with their existing provider. Test five visual directions, then implement the two that best fit paid demand.

This is an independent research repository. The Creative Life Path remains a separate publication and a read-only reference. No production infrastructure, personal exports, customer data or account secrets belong here.

## Review in this order

1. Open [index.html](index.html) in a browser from a local copy. Compare five theme sketches and change the cost assumptions. No build or account required.
2. Review [competitors, commercial constraints and the price experiment](research/economics.md).
3. Review [database, authentication, editor and migration decisions](research/engineering.md).
4. Use [Judith’s case study, interview kit, pilot offer and scorecard](research/pilot.md).

## Product brief

**Buyer** A writer with an existing newsletter and a growing archive who can point to a specific launch, book, rebrand or migration deadline. Their job is to turn scattered essays into a searchable, curated publication while continuing to reach existing subscribers.

**Proposed promise** Choose a design, approve the move and publish the next essay independently. Know in advance what you own, what renews and how to leave.

**Pilot acceptance** A writer can bring ten public pieces into private review, choose what appears on the homepage, write and schedule a new article, link a book or newsletter, and export the result. Only publish after approval. Writer retains domain access and receives a portable copy plus operating instructions. Exclude automatic republication, native reader billing, open-ended custom design and lifetime support.

**Working identity** Writers Platform is an internal project name. Explore Letterhouse (literary), Inkstead (ownership) and The Writer’s Desk (utility) in interviews. Names and trademarks are unverified. Do not invest in a public identity until the offer is understood.

## Sprint outcome and proposed sequence

| Order | Owner | Deliverable and decision |
|---|---|---|
| Completed here | Duke · review | Architecture assessment, six-market comparison, provider rate card, pricing calculator, first five theme studies, local importer and pilot kit |
| 1 · Next working session | Judith + Duke | Obtain consent and a posts-only export. Select ten representative pieces. Establish baseline tasks and time. |
| 2 · Days 2–3 | Engineering | Run private ZIP rehearsal. Reconcile source counts, review exceptions, test real formatting and save a sanitized regression example. No unattended sync. |
| 3 · Days 4–6 | Engineering + Judith | Try the same 10k-word story in Tiptap and Lexical. Test offline recovery, mobile editing and round-trip export. Select the editor only after scoring. |
| 4 · Days 1–7 in parallel | Judith | Run founder observation and independent interviews. Show the five directions and the total ownership price. Record evidence privately. |
| 5 · Days 7–9 | Duke | Validate two isolated deployments with synthetic users, restore a full export, measure infrastructure and review commercial terms. |
| 6 · Day 10 | Both | Decide whether to sell the pilot, narrow it to archive services or revisit the buyer. Agree on ownership, support boundaries, seller and refund terms first. |

Dates are relative estimates. The tasks after the first row require new evidence. There is no paid demand, customer onboarding, live sync or production environment claimed by this sprint.

## Run the experiment

Use Python 3.11+ in a virtual environment. Run from this directory.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m unittest discover -s tests -v
python3 prototype/importer.py private/feed.xml --origin https://example.substack.com
python3 prototype/importer.py private/posts.zip --origin https://example.substack.com --out private/drafts.json
```

Replace example paths and origins with the actual approved publication. Without --out the command prints aggregate counts and runs twice in memory. With --out it writes private JSON and compares against that file on subsequent runs. Use a separate file per writer. Only use trusted local files, never commit the originals or output. Re-import conflicts require manual review. The script is a format experiment without networking or publishing. See [the limits](research/engineering.md#importer-before-themes).

To read the dashboard locally, open index.html directly. The Markdown links open as source in some browsers. Read them in GitHub for formatted tables.
