# SavingsTactic Migration & Audit Report

**Status:** Migration and production-build checks pass. This report distinguishes resolved math/engineering findings from retailer, reward-program, privacy, and commercial claims that still require current-source verification before publication.

## Executive summary

- Migrated **69 MDX pages** into a Next.js App Router repository using strict TypeScript, React, Tailwind, and MDX. The latest production build prerendered **90 pages**.
- Preserved legacy content slugs and compatibility redirects. Rebuilt the shared publication shell, responsive receipt/editorial components, legal disclosures, section archives, calculator routes, structured data, sitemap, robots, and Open Graph image route.
- Restored the calculator modes, presets, unit conversions, saved targets, CSV export, legacy URL/storage compatibility, rebate-ledger states and export, ration-calculator defaults, newsletter form, and public service worker.
- Removed **34** unapproved or unsupported monetized URL occurrences; consolidated approved destinations in a typed affiliate registry. **29** migrated content routes are marked as having affiliate placements.
- Added automated math/link/SEO/tool checks, production route smoke testing, a GitHub Actions workflow, and a contributor README.
- Current validations: `npm run check:site` passed; `npm audit --audit-level=low` found **0 vulnerabilities**; `npm run build` succeeded; `npm run check:smoke` passed.

## Migration and site structure

The repository uses the App Router and strict TypeScript with Tailwind styling and server-rendered MDX. The shared visual language uses paper `#F7F5F0`, white `#FFFFFF`, ledger `#F2EFE9`, ink `#1C1B18`, navy `#0F3D68`, amber `#B45309`, and forest `#143628`, with Helvetica/Arial typography and tabular/monospace figures. Shared navigation, receipt and section components, diagnostic tables, calculator controls, and light disclosure/footer treatments replace page-specific legacy markup.

Content pages carry canonical legacy slugs and frontmatter. Article, breadcrumb, and organization structured data are centralized; `robots.txt`, `sitemap.xml`, and `/opengraph-image` are available as routes. Compatibility redirects preserve `/index.html` and the audited legacy Walgreens and Walmart/Ibotta paths. The blog archive count is rendered from its 17 cards rather than a stale hard-coded count.

### All 69 migrated public routes

**Tactics — 35**

- `/tactics/best-budget-solar-generators-power-outage.html`
- `/tactics/best-receipt-scanning-apps-stacked.html`
- `/tactics/can-you-cancel-walgreens-curbside-order-after-coupons.html`
- `/tactics/can-you-stack-manufacturer-coupons-with-ibotta-walmart-pickup.html`
- `/tactics/can-you-stack-target-circle-offers-on-instacart-grocery-delivery.html`
- `/tactics/can-you-use-paper-and-digital-coupons-together-publix.html`
- `/tactics/did-not-pick-up-walgreens-order-what-happens.html`
- `/tactics/digital-coupon-not-working.html`
- `/tactics/does-aldi-take-coupons-or-price-match.html`
- `/tactics/does-sams-club-take-manufacturer-coupons.html`
- `/tactics/dollar-general-app-price-higher-at-checkout.html`
- `/tactics/dollar-general-penny-shopping-clearance-list.html`
- `/tactics/gta-6-storage-fix-best-ps5-xbox-ssd.html`
- `/tactics/how-do-kroger-fuel-points-work.html`
- `/tactics/how-to-calculate-shrinkflation.html`
- `/tactics/how-to-get-gta-6-cheaper-gift-card-stacking.html`
- `/tactics/how-to-roll-walgreens-register-rewards.html`
- `/tactics/how-to-use-ibotta-on-kroger-pickup-receipts.html`
- `/tactics/how-to-use-walgreens-cash-on-spend-deals.html`
- `/tactics/kroger-digital-coupons-not-working.html`
- `/tactics/kroger-pickup-substitute-item-digital-coupon-not-applied.html`
- `/tactics/pickup-vs-in-store-digital-coupon-rules.html`
- `/tactics/publix-bogo-coupon-stacking.html`
- `/tactics/stretch-grocery-budget-gift-cards.html`
- `/tactics/target-circle-360-delivery-fees-and-digital-coupons.html`
- `/tactics/upside-app-not-tracking-gas-cash-back.html`
- `/tactics/walgreens-cash-rewards-hacks.html`
- `/tactics/walgreens-digital-coupon-not-applying-pickup-order.html`
- `/tactics/walgreens-manufacturer-vs-store-register-rewards.html`
- `/tactics/walgreens-register-rewards-expiration-date.html`
- `/tactics/walmart-digital-coupons-disappeared-from-app.html`
- `/tactics/what-happens-to-target-circle-bonus-when-you-return.html`
- `/tactics/when-do-walgreens-cash-rewards-expire.html`
- `/tactics/why-digital-coupons-fail-at-register.html`
- `/tactics/why-instacart-prices-higher-than-in-store-walmart-kroger.html`

**Rewards — 12**

- `/rewards/can-you-use-cvs-extrabucks-on-gift-cards.html`
- `/rewards/cvs-98-percent-rule-calculator.html`
- `/rewards/cvs-clearance-markdown-schedule.html`
- `/rewards/cvs-coupon-center-not-printing.html`
- `/rewards/cvs-digital-coupon-not-working.html`
- `/rewards/cvs-extrabucks-expired-what-to-do.html`
- `/rewards/cvs-extrabucks-hacks.html`
- `/rewards/cvs-extrabucks-not-printing-self-checkout.html`
- `/rewards/cvs-extracare-vs-walgreens-rewards.html`
- `/rewards/cvs-returns-extrabucks-reversed.html`
- `/rewards/do-cvs-coupons-count-toward-extrabucks-spend-deals.html`
- `/rewards/how-to-get-cvs-extrabucks-back-after-refund.html`

**Earn — 8**

- `/earn/how-to-get-free-publix-gift-cards-legit.html`
- `/earn/how-to-get-free-target-gift-cards-target-circle.html`
- `/earn/ibotta-freebies-moneymakers-this-week.html`
- `/earn/ibotta-vs-fetch-for-grocery-receipts.html`
- `/earn/legit-consumer-panel-rewards-reviews.html`
- `/earn/receipt-apps-vs-consumer-panels.html`
- `/earn/target-circle-360-vs-free-target-circle.html`
- `/earn/walmart-cash-and-ibotta-together.html`

**Credit — 1**

- `/credit/how-to-build-credit-for-free-without-security-deposit.html`

**Tools — 4**

- `/tools/emergency-food-water-calculator.html`
- `/tools/free-grocery-price-book-template.html`
- `/tools/grocery-rebate-and-savings-ledger.html`
- `/tools/grocery-unit-price-calculator.html`

**Downloads — 1**

- `/downloads/grocery-cheat-sheet.html`

**Legal and trust — 8**

- `/about.html`
- `/affiliate-disclosure.html`
- `/authors.html`
- `/contact.html`
- `/deals-disclaimer.html`
- `/editorial-guidelines.html`
- `/privacy.html`
- `/terms.html`

Section landing pages and archive routes are implemented separately from these 69 MDX content routes, including `/tactics/`, `/rewards/`, `/earn/`, `/credit/`, `/tools/`, `/downloads/`, `/blog/`, and `/blog/index.html`.

## Math, copy, and behavior corrections

- **Cash now versus reward later:** examples label checkout cash separately from pending or conditional rewards and show net-after-reward only as an estimate if the credit clears. Illustrative reconciliations include Walgreens `$18 now / possible $3 later / estimated $15 net`; Sam’s `$11.50 now / up to $1.80 later / estimated $9.70`; Kroger `$21 now / possible $2 later / estimated $19`; receipt stack `$4.74 now / up to $0.60 later / estimated $4.14`; Target `$10 now / possible $1.50 later / estimated $8.50`; and ALDI `$3.49 now / possible $0.30 later / estimated $3.19`.
- **Discounted gift card example:** `$150 shelf price → $118 paid for gift cards → $108.56 after a 8% discounted-card purchase → $101.06 only if a $7.50 reward clears`. The conditional cashback is not treated as money paid at checkout.
- **Solar sizing:** 1,508 Wh of AC demand at 85% conversion efficiency requires approximately `1,508 ÷ 0.85 = 1,774 Wh` of battery capacity, before other real-world margins.
- **Shrinkflation:** an 18 oz package replaced by 15.3 oz is 15% less product; at an unchanged price, the unit price rises by about 17.6%, not 20%.
- **CVS calculator:** 98% of a $30 advertised threshold is $29.40 arithmetic, explicitly framed as an estimate/heuristic rather than a guaranteed corporate rule. The full calculator and quick reference now use the same model.
- **Unit-price calculator:** restores weight, volume, count/load, and paper-per-100-sheet modes; pasta/oil/detergent/paper presets; common conversions; checkout-winner comparison; saved price targets with remove/clear and CSV export; and legacy query keys `mode,item,ap,as,au,ac,ar,bp,bs,bu,bc,br`, plus `ax,bx` for paper sheets per roll. It retains `savingstactic_price_book_v1` and registers `/sw.js`.
- **Savings ledger:** restores `st_household_rebate_ledger_v1`, store/item fields, pending/paid/reversed reward states, CSV export, and an instant-discount clamp at the shelf price.
- **Emergency ration tool:** defaults to two people for seven days, uses one gallon per person per day, bounds people/days inputs, and labels calorie limits as UI bounds.
- **Newsletter and service worker:** restored the original Brevo `EMAIL` form field and `/sw.js` with cache namespace `savingstactic-v4`.
- **About/editorial copy:** removed unsupported claims that every policy is checked against corporate terms with visible timestamps, that payout minima and cash-out methods are consistently stated, and that Gumroad products fund the site. The page now describes a current-source-first standard, explicitly treats unverified claims as needing review, distinguishes examples from guaranteed earnings, and discloses approved affiliate commissions.

## Affiliate audit

The typed source of truth is [`src/data/affiliates.ts`](./src/data/affiliates.ts); [`AffiliateLink.tsx`](./src/components/AffiliateLink.tsx) refuses to render a monetized link unless its registry record is approved. Approved links use `rel="nofollow sponsored noopener"`, `target="_blank"`, and an inline commission note; the shared footer carries the site disclosure. `check:links` validates registry IDs, link attributes, disclosures, and internal references.

**Removed or replaced: 34 source URL occurrences.** The inventory records 25 generic Amazon search URLs, 3 unapproved direct Amazon ASINs, 2 cred.ai referrals, 1 unverified Upside tracking URL, 2 unrecognized Ibotta/Fetch terms/referral URLs, and 1 Gumroad product URL pending verification. Generic `amazon.com/s?k=...` links are no longer used for editorial affiliate placements. The 3 unapproved ASINs were replaced only where an approved direct-ASIN registry entry was appropriate; otherwise the offer CTA was removed.

Registry entries recorded in this historical audit (see the registry for current entries):

- Amazon direct ASINs at the time: `amazon-coupon-wallet` (B07K88K67M) and `amazon-b0b71r1y9m` (B0B71R1Y9M), both since retired after returning 404, and `amazon-b004164sra` (B004164SRA).
- Ibotta (`ibotta`), Fetch (`fetch`), Rakuten (`rakuten`), and PrizeRebel (`prizerebel`) use the approved destinations recorded in the registry.
- Upside (`upside`) and the Gumroad price-book product remain URL-pending; the personal Upside referral code was removed from public content after Upside terms prohibited publishing it on a website or blog; no tracking or product URL is invented. The unsupported ledger-page receipt-organizer/scanner CTAs and Gumroad CTA were removed.

**29 migrated routes are marked with approved affiliate placements:**

- Tactics: `/tactics/best-budget-solar-generators-power-outage.html`, `/tactics/best-receipt-scanning-apps-stacked.html`, `/tactics/can-you-cancel-walgreens-curbside-order-after-coupons.html`, `/tactics/can-you-stack-manufacturer-coupons-with-ibotta-walmart-pickup.html`, `/tactics/can-you-stack-target-circle-offers-on-instacart-grocery-delivery.html`, `/tactics/did-not-pick-up-walgreens-order-what-happens.html`, `/tactics/does-aldi-take-coupons-or-price-match.html`, `/tactics/does-sams-club-take-manufacturer-coupons.html`, `/tactics/dollar-general-app-price-higher-at-checkout.html`, `/tactics/dollar-general-penny-shopping-clearance-list.html`, `/tactics/gta-6-storage-fix-best-ps5-xbox-ssd.html`, `/tactics/how-to-get-gta-6-cheaper-gift-card-stacking.html`, `/tactics/how-to-use-ibotta-on-kroger-pickup-receipts.html`, `/tactics/kroger-pickup-substitute-item-digital-coupon-not-applied.html`, `/tactics/pickup-vs-in-store-digital-coupon-rules.html`, `/tactics/target-circle-360-delivery-fees-and-digital-coupons.html`, `/tactics/walgreens-cash-rewards-hacks.html`, and `/tactics/why-instacart-prices-higher-than-in-store-walmart-kroger.html`.
- Rewards: `/rewards/cvs-coupon-center-not-printing.html` and `/rewards/do-cvs-coupons-count-toward-extrabucks-spend-deals.html`.
- Earn: `/earn/how-to-get-free-publix-gift-cards-legit.html`, `/earn/how-to-get-free-target-gift-cards-target-circle.html`, `/earn/ibotta-freebies-moneymakers-this-week.html`, `/earn/ibotta-vs-fetch-for-grocery-receipts.html`, `/earn/legit-consumer-panel-rewards-reviews.html`, and `/earn/walmart-cash-and-ibotta-together.html`.
- Tools: `/tools/emergency-food-water-calculator.html`, `/tools/free-grocery-price-book-template.html`, and `/tools/grocery-rebate-and-savings-ledger.html`.

The page-level list and removal reasons are also recorded in [`migration-source-inventory.json`](./migration-source-inventory.json). The source findings and outstanding checks are in [`AUDIT_SOURCE_FINDINGS.md`](./AUDIT_SOURCE_FINDINGS.md).

## Claims still needing primary-source or account-level verification

These are known open editorial risks, not verified facts. Before publishing a definite claim, record the current official source, review date, and relevant store, region, account, offer, and redemption conditions.

- **Walgreens:** pickup cancellation/auto-void timing; authorization release; reward restoration and posting times; coupon return/expiration behavior; booster progress; cash-on-spend interactions; Register Rewards stacking and expiration. Some current copy still states exact pickup and reward-timing sequences without supporting citations.
- **CVS:** the $29.40/98% heuristic is not a universal promise; exact coupon order, which coupons count toward qualifying spend, threshold CRT stacking, reward expiration and delivery, returns/clawbacks, exclusions, clearance markdowns, and customer-service replacement practices need offer-specific sources. A few older help pages still describe categorical 98% or 100% triggers and exact expiry windows.
- **Publix and ALDI:** state-specific BOGO and coupon stacking, coupon limits, paper coupon and price-match rules, Twice as Nice, reward eligibility, and gift-card settlement.
- **Sam’s Club and Dollar General:** manufacturer-coupon acceptance, Instant Savings/Scan & Go/rebate interaction, penny-item handling, markdown schedule/stages, shelf-price overrides, and coupon thresholds.
- **Kroger:** fuel-point multipliers and gallon limits, digital-coupon limits, pickup receipts/substitutions/refunds, and Upside interactions.
- **Target and Instacart:** Circle offer transfer/exclusions, RedCard behavior, return proration, Circle 360 fees and free-delivery thresholds, price markups, and account/location rules.
- **Upside and receipt/reward apps:** offer values, tracking windows, loyalty discounts, receipt and scan limits, duplicate-rebate rules, eligibility, account-dependent cash-out minimums, payout methods, and exact point conversion.
- **GTA 6 and other future/launch content:** product pricing/release timing, pre-order benefits, console/storage claims, and stated savings.
- **Credit and cred.ai:** credit-building outcome timing, reporting mechanics, fees, account-funding requirements, referral eligibility/value, and score-impact claims. The unapproved cred.ai links and concrete bonus claim were removed; general credit claims still need authoritative support.
- **Tools, Downloads, privacy, and legal pages:** program payout thresholds and reversals; coupon/markdown variability; Amazon disclosure and price language; third-party privacy/ad-tech behavior; response-time, PDF-delivery, subscriber, no-spam, and generalized welcome-bonus claims.

The updated About page states that unconfirmed claims need verification, but the list above is not a claim that every article has been fully re-sourced. Use [`AUDIT_SOURCE_FINDINGS.md`](./AUDIT_SOURCE_FINDINGS.md) as the detailed source-slug checklist. Several original-source claims remain in article copy and require editorial review before a high-confidence policy guide is published.

## Metadata and source-input gaps

- The migration inventory records **53 metadata gaps** inherited from the source, including missing publication dates, author attribution, and/or reviewer attribution. Unknown values were not fabricated; the route metadata and SEO checks validate the available canonical URL and 140–160 character description requirements.
- The inventory’s `description_chars` values were refreshed from final MDX frontmatter; all 69 counts now match the migrated pages.
- No `math_audit.csv` was present in the supplied workspace, so the final audit could not be compared against that requested calculation sheet.
- The supplied one-page `share.gemini.PDF` produced no extractable text. It was not used as a source for policy or math claims.
- There are no unsupported cred.ai referrals, unverified Upside tracking URLs, or Gumroad destination URLs in the approved live-link registry. Pending entries remain `url: null`.

## Quality checks and repeatable workflows

| Command | Result | Coverage |
| --- | --- | --- |
| `npm run check:math` | Passed | 69 MDX pages, metadata descriptions, receipt example, and audited calculations |
| `npm run check:links` | Passed | 69 routes, 152 internal references, affiliate IDs/attributes/disclosures |
| `npm run check:seo` | Passed | Canonicals, unique routes, 140–160 character descriptions, robots, sitemap, Open Graph, JSON-LD |
| `npm run check:tool-behavior` | Passed | Calculator modes/conversions/presets/query state, saved price book, ledger, ration bounds, newsletter, service worker, removed-claim regressions |
| `npm run typecheck` | Passed | Strict TypeScript, `tsc --noEmit` |
| `npm audit --audit-level=low` | Passed | 0 vulnerabilities reported |
| `npm run build` | Passed | Next.js 16.5.3 production build; 90 pages prerendered |
| `npm run check:smoke` | Passed | 9 representative content routes, robots, sitemap, Open Graph image, `/sw.js`, and 3 legacy redirects |

`npm run check:site` runs the math, link, SEO, tool-behavior, and type checks. `npm run check:smoke` is run after the build. GitHub Actions in [`.github/workflows/site-quality.yml`](./.github/workflows/site-quality.yml) runs the validation suite, npm audit, production build, and smoke test. See [`README.md`](./README.md) for setup and editorial workflow.

## Archive contents

The clean repository ZIP contains source, MDX, scripts, metadata, and lockfiles. It excludes `node_modules`, `.next`, `.git`, caches, compiled output, and other generated artifacts. This report, the source findings inventory, and the route inventory are included in the archive.
