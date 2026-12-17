# What should the first customer pay?

Research snapshot • 17 December 2026 • USD unless specified

**Test $399 once for a finished, handed-over publication.** Quote the ongoing provider bill alongside it. Run the first two installations on customer-controlled accounts. A self-service theme-only product can be cheaper once setup genuinely requires no human intervention. Selling managed care makes sense only after provider terms and support time have been checked.

## What writers can buy instead

Published list prices are reference points. Annual equivalents require annual billing. Country, currency, taxes and promotions can change what a buyer sees. These products bundle different services.

| Alternative | Public offer observed | Reason someone might stay | Test for us |
|---|---|---|---|
| [Substack](https://support.substack.com/hc/en-us/articles/360037607131-How-much-does-Substack-cost) | Free publishing, 10% of paid subscriptions plus processing | Familiar newsletter and paying readers | Can an archive add enough value while they keep Substack? Retaining paid subscriptions there retains its fees. |
| [Journo Portfolio](https://www.journoportfolio.com/pricing/) | Pro $10/mo annual or $12 monthly, automatic article import and backups | Closest challenge to our migration pitch | Have the buyer compare a portfolio of links with a structured, editable archive of their own work. |
| [Ghost](https://ghost.org/pricing/) | Starter $18/mo annual, Publisher $29/mo annual at the starting audience tier | Publishing, newsletter and memberships together | Could a Ghost setup service meet their needs sooner? Run the same writing task there. |
| [WordPress.com](https://wordpress.com/pricing/) | Personal $4/mo annual or $9 monthly on the displayed rate card | Low entry price and extensive customization | Is a curated site with migration and setup worth the difference? |
| [Squarespace](https://www.squarespace.com/pricing) | Basic showed $19 and $25 monthly equivalents across billing choices | Broad visual design and business tools | Time a first article, a homepage change and a book cover update. |
| [Medium](https://help.medium.com/hc/en-us/articles/115004545567-Medium-plans) | Pro Writer Tools includes custom domain support | Simple publishing and an existing audience | Ask what the writer needs beyond a domain, e.g. organized series or a catalogue. |

The assumption to challenge is that independence alone commands a premium. Ghost Publisher at $348 for a year is cheaper than the proposed setup alone. Our strongest potential buyer has an existing library, an immediate launch reason and an aversion to doing migration and configuration themselves. If they only want automated article collection, consider recommending an existing service.

## Provider rate card and commercial checks

| Component | Published basis | Model and decision |
|---|---|---|
| [Vercel Pro](https://vercel.com/pricing) | Starts at $20/mo with $20 usage credit. [Fair use](https://vercel.com/docs/limits/fair-use-guidelines) restricts Hobby to personal noncommercial use. | Model one paid team base per independent site. Shared scenario assumes one operator team with no additional paid seats. Verify hosting rights, seats, customer access, transfer, bandwidth, image processing and spending controls before offering shared care. The credit is included once, never deducted from the base price. |
| [Neon Launch](https://neon.com/pricing) | $0.106 per CU-hour and $0.35 per GB-month. Restore history $0.20/GB-month of changes. Additional usage can apply. | 60 CU-hours and 1 GB are $6.71. This assumes 240 hours active at 0.25 CU. At 730 hours active at that size, compute and storage reach $19.70. Cache public pages and measure wakeups from analytics, cron and feeds. |
| [Firebase](https://firebase.google.com/pricing) | Standard Firestore allowances include 1 GiB storage and 50k reads and 20k writes per day. Identity Platform standard methods show 50k monthly active users at no charge. SMS has separate pricing. | Document access patterns, location, indexes, backups and outbound traffic decide actual cost. [Billing rules](https://firebase.google.com/docs/firestore/pricing). Example 1,000 uncached visits × 25 reads = 25k/day before studio traffic. 3,000 × 25 = 75k/day. No dollar estimate without a region. |
| [Firebase SQL Connect](https://firebase.google.com/docs/data-connect) | PostgreSQL via Cloud SQL. [Pricing](https://firebase.google.com/pricing) shows three-month trial, then instance pricing from $9.37/mo depending on configuration, plus operations beyond allowance. | Compare a dedicated instance only if the Google ecosystem materially reduces engineering time. |
| [R2 Standard](https://developers.cloudflare.com/r2/pricing/) | 10 GB-month, 1M Class A and 10M Class B operations in shared monthly free allowance. Current $0.015/GB-month above allowance. Provider lists a transition to $0.0185 in 2027. | Egress from R2 is free. Other processing and delivery can cost extra. Track image transformations, retained originals and backups. |
| [Ghana Paystack](https://paystack.com/gh/pricing) | 1.95%, international cards charged and settled in cedis by default. [Stripe country list](https://stripe.com/global) places Ghana in its extended network. | Conditional scenario for a qualifying Ghana business. Confirm entity, currency, recurring payment support, refunds, tax, disputes and payout route before charging. Do not assume US Stripe pricing or onboarding. |
| [Tiptap](https://tiptap.dev/open-source-to-platform) | MIT core editor. Hosted services and commercial extensions have separate terms. | Start with open-source extensions, record licenses and review export and collaboration costs before committing. |

## Cost experiment

Open [the adjustable calculator](../index.html#pricing). Editing the provider base, labour or traffic assumptions immediately changes the target prices. The calculator treats R2 and Neon unit prices as fixed for this review.

Setup defaults use four combined hours for Duke and Judith at $40/hour, $40 acquisition, $35 initial support and a 1.95% payment fee. Time every onboarding call, review and correction. Do not count the same hour twice.

| Setup | Contribution after direct costs | Margin |
|---|---:|---:|
| $249 | $9.14 | 3.7% |
| $349 | $107.19 | 30.7% |
| $399 | $156.22 | 39.2% |
| $399 with six hours of delivery | $76.22 | 19.1% |

A 35% contribution target implies a setup price of about $373 at four hours. At $399, stop and re-scope beyond 4.41 hours. For an extra $99 archive service, only about 93 minutes of labour fit that same margin before other costs. Price complex cleanup after a sample.

| Monthly scenario | Per-site nonpayment cost | Contribution at $19 | At $39 |
|---|---:|---:|---:|
| One site on its own paid team, 15 minutes support | $39.71 | −$21.08 | −$1.47 |
| Five sites sharing the base, 15 minutes support | $23.73 | −$5.10 | $14.51 |
| Five sites sharing the base, 45 minutes support | $43.73 | −$25.10 | −$5.49 |

The five-site case uses $4 hosting allocation, $6.71 database, $0.015 allocated media, $3 other services and $10 support per site. At $39 and 35% target, the support budget is roughly 16 minutes. At one site the corresponding price floor is about $63. No forecast of customer count is implied.

**First-year buyer cost** at these assumptions is $755.52 for a $399 handoff plus $29.71/mo independent infrastructure, or $867 for setup plus $39/mo care including shared infrastructure. Add domain, tax, external subscriptions and usage above budget. An existing provider account may lower the incremental cost. Neither figure includes a custom design, a newsletter sending service or a guarantee of lifetime maintenance.

**Before selling** agree who owns the domain, accounts, files, theme license and code. Document update responsibilities, export and exit process, service limits, cancellation, support hours, refunds, data deletion, image rights and incident handling. Verify local requirements with appropriate advisers. Keep a monthly cost ledger and review after customers 1, 3 and 5. Ongoing development, founder overhead, taxes and fixed costs remain to be funded from contribution.
