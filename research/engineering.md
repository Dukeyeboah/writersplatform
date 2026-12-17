# Product and engineering blueprint

Decision record 01 • Proposed • 17 December 2026

## Data and identity

**Use Next.js and TypeScript with plain PostgreSQL on Neon. Evaluate managed Neon Auth first and keep Firebase Authentication as the alternate.** Each pilot gets its own deployment, database project, storage boundary and secrets. Keep one versioned codebase and site configuration per install. No customer forks. Test a full transfer before claiming ownership. A managed fleet with shared infrastructure is a different operating model.

| Question | Firebase Firestore | Neon PostgreSQL |
|---|---|---|
| How does a series share essays with other collections? | Documents plus references or duplicated projections maintained by the app | Join tables with unique positions and foreign keys |
| How do we prevent duplicates across repeated imports? | Stable document keys with transactional checks and an index for aliases | Unique source identity and alias constraints in a transaction |
| How does editor recovery work? | Client caching and live document subscriptions can help. Conflict handling is still needed. | Local IndexedDB queue plus server revisions and explicit conflict checks |
| How do we search and report? | Design queries and indexes in advance. Evaluate separate search for rich ranking. | Start with text search, weighted titles and SQL reporting |
| How does a writer leave? | Build an export independent of document paths and access rules | Portable database dump plus reader-friendly HTML, Markdown, JSON and media |
| Best reason to choose | Native mobile and realtime collaboration dominate | Web publishing, relations, archive integrity and portability dominate |

Firebase is a suite. [Firestore](https://firebase.google.com/docs/firestore) is its document database and [SQL Connect](https://firebase.google.com/docs/data-connect) uses PostgreSQL. [Firebase Authentication](https://firebase.google.com/docs/auth/admin/verify-id-tokens) can authenticate a Next.js backend that stores publications in Neon. Verify tokens on the server, map issuer and subject to an internal user, then authorize each publication and action. Never accept a site ID as proof of access.

[Neon Auth](https://neon.com/docs/auth/overview) keeps authentication data alongside Postgres and supports branching. Validate Next.js compatibility, email delivery, MFA options, recovery, production availability, regions, account transfer and user export in a disposable project. Use synthetic identities for branch previews. If required flows fail, test Firebase Auth with the same Postgres schema. Avoid maintaining both providers in the MVP. Compare billed users and SMS on the [rate card](economics.md).

**Acceptance exercise** Create two owners and two sites. Test invite, verified sign-in, forgotten password, session revocation and domain changes. A user on A must be denied reads, writes, search, preview, export and signed media access on B. Revoke old sessions after reset. No platform operator access without consent and logging. Never store a password for later display in the new product. Use one-way credentials and reset links. Provide separate recovery for the account owner.

## Read-only case study

Reviewed The Creative Life Path at commit 4def38f. This is a focused architecture review, not a security assessment. No application files, credentials, customer records or media were copied into this repo.

| Observation | New implementation | Acceptance test |
|---|---|---|
| components/Publication.tsx reads a single site and renders Markdown blocks. | Separate typed article and section data from five presentation layers. | Switch layouts twice and compare content hashes, canonical links and order. |
| components/Studio.tsx keeps a tab recovery copy. | Store local changes per account, article and revision, with explicit upload status. | Kill the tab offline and recover the last local draft on that device after authentication. |
| app/api/studio/route.ts saves whole editions with a 3,900,000 byte ceiling. | Save revisioned articles independently, use paginated queries and transactional publication. | Two authors saving unrelated entries never collide. Competing changes to one draft require explicit resolution. |
| lib/model.ts combines content types into one entry. | Separate article, series, page, product and media records with shared navigation references. | Updating a product changes all recommendations without rewriting posts. |
| lib/access.ts implements one shared administrator. | Managed identity with owner and editor roles, later reader entitlements. | Remove an editor without changing an owner’s credentials. |
| app/media/[id] and scripts/provision.mjs serve public uploads and initialize databases. | Private draft bucket, public derivatives, per-site quotas and repeatable clean installs. | Unpublished images stay private. Restore an export into a fresh environment with no original service dependency. |

### Proposed records

- Publication, Domain, ThemeConfig, NavigationItem and HomeSection describe the site. A domain must be verified before activation.
- User and StaffRole grant editorial access. SitePurchase and PlanFeature control what a writer bought from us.
- Article, ArticleRevision, Topic, ArticleTopic, Series and SeriesChapter preserve structure. Stable IDs survive slug edits. Redirect stores historical paths. Article has separate draft and published revision pointers.
- Product and Recommendation link commercial content by ID. MediaAsset tracks storage, alt text, captions, credits, rights, source and visibility.
- ImportRun, SourceItem and SourceAlias preserve source ID, original URL, digest and review decision. Use a unique constraint per publication, provider and external ID. Track canonical aliases separately. Store local edits independently.
- Later, Reader, MembershipPlan, Subscription, Entitlement and PaymentEvent govern access to a single writer’s premium material. A customer paying us never grants them another writer’s paid content.

## Importer before themes

Run the [local experiment](../README.md#run-the-experiment) with an authorized sanitized ZIP. [Substack documents exports](https://support.substack.com/hc/en-us/articles/360037466012-How-do-I-export-my-posts) and [public RSS](https://support.substack.com/hc/en-us/articles/360038239391-Is-there-an-RSS-feed-for-my-publication). Neither establishes archive completeness or an entitlement to redistribute work.

**Observed trial** Judith’s public feed returned 20 items. The first pass prepared 20 in-memory review records. The second returned 20 unchanged. There were 113 image references without supplied alt text, 12 iframes, 9 forms and 140 buttons removed or flagged. Image counts are references, not unique files. We retained no articles in this repository. The trial establishes parsing and repeatability only. No ZIP from Judith, permission to publish, full-text parity, subscriber data or payment access was assumed.

**Prototype boundary** RSS 2.0 and an assumed posts.csv + posts/<post_id>.html layout. ZIP uses a strict published and public allowlist. Unknown, draft, paid and missing ZIP rows are skipped. RSS is always unverified and private. Only HTTPS references survive. Embeds and forms require replacement. The output is a preliminary tree, not ready-to-render HTML. It never downloads media or publishes. Links, labels, unsupported tables, relative paths, formatting, slugs and timestamps need review. Rediscovered conflicts leave the existing record untouched. Identifier or URL changes, partial feeds and imports in different orders can require manual reconciliation.

**Next sample** Obtain a posts-only copy from Judith with permission. Exclude subscriber files and private articles before sharing. Keep it outside Git. Compare at least 10 varied entries including long text, images, captions, a revised title, embeds and non-English characters. Add artificial restricted cases. Produce a report listing each source and one disposition (new, unchanged, conflict, excluded, failed). Every source must be accounted for. Require zero private leaks, zero silent overwrites and zero duplicates on repeat. For each image verify rights, preview, edit alt text and obtain consent before copying to permanent storage. Let the writer choose excerpt + link, original canonical or owned canonical. Preserve the original on a nonexclusive reprint by default. Test deleting the batch without removing edits made afterward.

Before handling customer uploads, sandbox the parser, enforce decompression, memory, depth and CPU limits, validate every redirect and destination for any future media fetcher, and sanitize at render time. The CLI is for trusted local files only. Continuous sync requires permission and terms review, source edit detection, retry, a pause switch and measured operating cost. Never silently publish from RSS.

## The editor as the main product

Prototype one realistic article in [Tiptap Core](https://tiptap.dev/open-source-to-platform) and [Lexical](https://lexical.dev/). Start with Tiptap for its schema and extension model. Score actual editing behavior before choosing commercial extensions.

| Test | Weight | Passing behavior |
|---|---:|---|
| Paste and import fidelity | 25 | Google Docs, Word, Markdown and imported trees preserve headings, emphasis, links, lists, footnotes and captions. Flag losses. |
| Recovery and revisions | 25 | Local write within 1 second, server acknowledgement target within 3 seconds when online. Explicit offline, saving, saved and conflict indicators. Restore an earlier revision without touching live text. |
| Writing comfort | 20 | Calm central column, optional outline, slash menu, selection toolbar, keyboard shortcuts, undo and clean focus mode. No focus jumps during saves. |
| Mobile and accessibility | 15 | Test iOS Safari, Android Chrome, keyboard-only, IME, screen reader labels, visible focus and 200% zoom. |
| Long-form performance | 10 | 10k words, 20 photos, no missing input, p95 input-to-paint under 100 ms on the reference device. |
| Exit and licensing | 5 | Round-trip structured JSON, readable HTML and Markdown. Document extension terms and cost. |

Score 1–5 per test and weight to 100. Any lost text or unintended publication disqualifies a build. Store a versioned document tree independently of the editor vendor. Keep a private draft separate from the public revision. Include inline product and newsletter references, never scripts. Test an interruption in the middle of a book excerpt, then edit the same paragraph in two tabs. Collaboration, AI and hosted document conversion can wait.

## Five design briefs

| Theme | Primary task | Distinctive design | Optional motion |
|---|---|---|---|
| Essayist | Read the next essay | Centered Caslon-style type, paper and charcoal, chronological list | Subtle line reveals |
| Journal | Browse stories and films | Ochre, olive, asymmetric photography, collections | Gentle image reveals |
| Author | Sample a book | Cover gallery, chapter excerpt, bibliography and buy links | User-triggered Three.js book opening and page turn |
| Explorer | Find stories by place | Wide landscape, destination index, field notes | Optional route drawing with a text index |
| Dispatch | Read and subscribe | Ink blue, numbered issues, prominent signup and archive by date | Short issue transitions |

Use design tokens and fixed editorial components. Every theme renders the same story, navigation, social metadata and accessible subscriptions. A Three.js book sample is a progressive enhancement. Ship a real HTML excerpt and cover first. Load 3D only after an explicit action, with keyboard controls, a static fallback for reduced motion, unavailable WebGL or constrained devices, and cleanup on exit. Test a curved page mesh with a spine pivot, lighting and shadows. No scroll hijacking. Require no 3D payload on initial load.

## Membership decision

A writer owns a publication. Readers can opt into free or paid access to that publication. This is separate from the writer buying our hosting plan. It does not require a drag-and-drop builder or a plugin marketplace.

1. Launch with a newsletter link, excerpts and outbound checkout. The external provider controls subscriber access. Label the experience honestly.
2. If readers need private content on the website, add verified reader accounts and a free library with revocation and export.
3. For native paid access, identify the seller, verify provider eligibility, use hosted checkout, verify signed payment events and process each event once. Include cancellation, grace periods, refunds and expired access. Protect pages, RSS, search, caches, APIs, previews and files. Test two publications with the same reader and different access levels. Budget ongoing operations.

Build stage 2 or 3 only after at least two independent writers demonstrate a recurring need and accept the incremental cost.
