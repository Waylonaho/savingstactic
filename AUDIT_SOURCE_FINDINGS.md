# SavingsTactic Migration — Source Audit Issue Inventory

## Scope and conventions

This inventory synthesizes eight supplied audit result groups: **Tactics**, **Rewards**, **Earn**, **Credit**, **Tools**, **Blog plus requested root legal/trust pages**, **Downloads plus specified root legal/trust pages**, and **Legal and trust pages**. The source review reported no scan failures. Findings below preserve exact source slugs and distinguish observed defects from claims that require external verification before publication.

The approved affiliate registry is the source of truth. Affiliate/referral links must use `rel="nofollow sponsored noopener" target="_blank"`; monetized pages need an FTC disclosure above the footer plus a concise contextual note. The registry-approved destinations are Ibotta (`https://ibotta.onelink.me/iUfE/8cc13c64?friend_code=jiiycks`), Fetch (`https://fetch.com/?referral=M9PDUJ`), Rakuten (`https://www.rakuten.com/r/WAYLON40`), PrizeRebel (`https://www.prizerebel.com/index.php?r=1801489`), and Amazon direct ASIN links. Upside remains URL-pending with no public referral code, because Upside terms prohibit publishing a personal referral code on a website or blog, until an approved affiliate tracking URL is verified. Generic `amazon.com/s?k=...` links are forbidden in editorial guides unless explicitly approved.

## Math and copy fixes

### Cross-site priorities

- Preserve and make explicit the distinction between **register cash paid now**, **pending rebate/reward value**, and **net-after-reward value**. This is a recurring migration risk in Tactics, Rewards, Earn, Tools, Credit, Blog, and Downloads.
- Remove or tailor repeated boilerplate, especially “Our goal is to do the hard math to help you save money and take the confusion out of shopping,” “Quick Action Checklist Before You Checkout,” “Free Shopper Toolkit,” and “Free Grocery Deal Mathulator.” Normalize “Mathulator” versus “calculator” only with route/analytics compatibility.
- Fix malformed HTML in `privacy.html`, especially the contact link that closes `</span>` before `</a>`; normalize other line-broken legal-page anchors without changing destinations.

### Tactics

- `tactics/how-to-calculate-shrinkflation.html`: opening example says 18 oz to 15.3 oz, while the worked example/calculator uses 15 oz and 20.0%. Align the inputs, example, and result.
- `tactics/best-budget-solar-generators-power-outage.html`: clarify whether “15% inverter loss” means output loss (divide by 0.85, yielding about 1,774 Wh from 1,508 Wh) or input loss (multiply by 1.15).
- `tactics/best-receipt-scanning-apps-stacked.html`: label the correct `$5.49-$0.75-$0.50-$0.10=$4.14` example as register out-of-pocket versus estimated/conditional Fetch value.
- `tactics/does-sams-club-take-manufacturer-coupons.html`: separate the `$12.00-$0.50-$1.80=$9.70` card charge from post-purchase rewards.
- `tactics/stretch-grocery-budget-gift-cards.html`: label `$150→$118→$108.56→$101.06` and 32.6% as a combination of gift-card discount and future/conditional receipt cashback, not all immediate cash savings.
- `tactics/why-instacart-prices-higher-than-in-store-walmart-kroger.html`: define the baseline for the stated `$35–$50 premium` and 35% Instacart+ estimate; the `$120+$6+$3.99+$18=$147.99` comparison itself reconciles.
- `tactics/dollar-general-penny-shopping-clearance-list.html`: mark `$4.99→$3.74→$1.50→$0.50→$0.01` as illustrative and store-dependent, not a universal markdown sequence.
- `tactics/how-to-use-ibotta-on-kroger-pickup-receipts.html`: show `$25-$4=$21` register charge and `$2` later cashback separately; “+ Reward / Rebate” currently reads as increasing cost.
- Copy defects: `tactics/can-you-stack-manufacturer-coupons-with-ibotta-walmart-pickup.html` has a truncated meta description ending “We break do”; `tactics/kroger-digital-coupons-not-working.html` says “ecpn receipt codes”; `tactics/how-to-calculate-shrinkflation.html` calls the tool “Free Grocery Deal Mathulator.”

### Rewards

- `rewards/index.html`: quick 98% calculator computes `(goal - CRT) * 0.98`, while the full calculator treats the 98% floor and CRT deduction differently. Fix ordering and document the model.
- `rewards/do-cvs-coupons-count-toward-extrabucks-spend-deals.html`: distinguish an advertised `$30` threshold from the commonly cited `$29.40` 98% benchmark; `$29.97` is not a guaranteed corporate threshold.
- `rewards/cvs-extrabucks-hacks.html`: title promises “$0 Out-of-Pocket,” but example says `$9.96 out of pocket`. Recast as cash paid versus net-after-reward, or change the title.
- `rewards/cvs-returns-extrabucks-reversed.html` and `rewards/how-to-get-cvs-extrabucks-back-after-refund.html`: examples use different reward values ($4 versus $5) and imply different refund outcomes. State the general clawback/tender-refund rule and mark examples as illustrative.
- `rewards/can-you-use-cvs-extrabucks-on-gift-cards.html`: date or identify the “$50 select gift cards → $10 ExtraBucks” seasonal example; do not present it as evergreen.

### Earn

- `earn/ibotta-vs-fetch-for-grocery-receipts.html` conflicts with `earn/receipt-apps-vs-consumer-panels.html`: 25 Fetch base points and 1,000 points ≈ $1 imply 40 receipts ≈ $1, not a $5 card. Explain bonuses/variable rates or correct the ranges.
- Earn index Fetch minimum cashout ($5–$10) conflicts with `earn/ibotta-vs-fetch-for-grocery-receipts.html` ($3–$5 / 3,000–5,000 points). Reconcile or qualify by account/offer.
- `earn/walmart-cash-and-ibotta-together.html`: distinguish “no minimum” spend/redemption from the `$25` MoneyCenter cash-out threshold.
- `earn/receipt-apps-vs-consumer-panels.html`: separate eligibility, chance/entry, odds, and payout; “Instant Eligibility,” “$100–$500 Reward Draws,” and “Low (30-Sec Survey)” overstate guaranteed reward potential.
- `earn/ibotta-freebies-moneymakers-this-week.html`: mark FAR examples as checkout cash versus pending rebate credit and add a specific review date for “this week.”
- `earn/how-to-get-free-target-gift-cards-target-circle.html`: qualify “spending $15 … leaves you down $10” as incremental out-of-pocket before valuing goods, tax, and other discounts.

### Credit, Tools, Blog, and Downloads

- `credit/how-to-build-credit-for-free-without-security-deposit.html`: “$0 out of pocket,” “no-deposit,” and “$0 (uses checking funds)” are ambiguous. Explain no security collateral versus required account funding/spending. Clarify whether the $25 referral benefit is cash, credit, or another reward, and avoid guaranteeing a FICO lift within one billing cycle.
- `/tools/grocery-rebate-and-savings-ledger.html`: coupon larger than shelf price is clamped to $0 register OOP, but KPI instant savings still adds the full coupon; validate inputs or reconcile totals. Keep pending/paid/reversed statuses and cash-versus-rebate labels explicit.
- `/tools/emergency-food-water-calculator.html` and `/tools/free-grocery-price-book-template.html`: replace generic `$12-$2-$1.50=$8.50` copy with tool-specific language and identify the rebate as pending/non-cash. Decide whether the ration calculator’s HTML 1,200-calorie minimum or JS 1,000-calorie clamp is authoritative.
- `/tools/grocery-unit-price-calculator.html`: preserve the intentional winner-by-checkout-unit-price behavior, but label it because users may expect rebate-adjusted comparison. Fix the “Saved” table-header/rendered-column mismatch.
- `/blog/`: static “14 Guides & Tools” conflicts with 17 `.archive-item` cards/runtime count; use the runtime count as the single source. Qualify GTA 6 10%–18% savings and the About-page `$0.05` versus `$15` example as pending/net versus immediate cash.
- `/downloads/grocery-cheat-sheet.html`: the source has no PDF URL or local success/redirect handler despite “Instant PDF redirect”; preserve provider behavior or correct the claim. Qualify “100% Free,” “No spam ever,” and “5,000+ smart grocery shoppers” unless substantiated.

## Affiliate governance

### Required replacements and placements

- Replace deprecated `https://referral.fetch.com/vvv3/referralemail` in `tactics/best-receipt-scanning-apps-stacked.html`, `tactics/can-you-stack-manufacturer-coupons-with-ibotta-walmart-pickup.html`, and `earn/index.html` with `https://fetch.com/?referral=M9PDUJ` and required attributes.
- Replace non-registry URLs in `tactics/how-to-use-ibotta-on-kroger-pickup-receipts.html` (`https://www.ibotta.com/referral/jiiycks`, `https://www.fetchrewards.com/referral/M9PDUJ`) with approved URLs. In `tactics/dollar-general-penny-shopping-clearance-list.html`, replace Rakuten `https://www.rakuten.com/r/jiiycks`/misused Ibotta code with `https://www.rakuten.com/r/WAYLON40`.
- Add first contextual approved links where high-intent mentions are currently unlinked: Tactics pages `tactics/does-aldi-take-coupons-or-price-match.html`, `tactics/does-sams-club-take-manufacturer-coupons.html`, `tactics/how-to-get-gta-6-cheaper-gift-card-stacking.html`, `tactics/stretch-grocery-budget-gift-cards.html`, `tactics/why-instacart-prices-higher-than-in-store-walmart-kroger.html`, `tactics/pickup-vs-in-store-digital-coupon-rules.html`, and `tactics/walgreens-cash-rewards-hacks.html`; Rewards `rewards/do-cvs-coupons-count-toward-extrabucks-spend-deals.html`; Earn `earn/how-to-get-free-publix-gift-cards-legit.html`, `earn/ibotta-freebies-moneymakers-this-week.html`, `earn/ibotta-vs-fetch-for-grocery-receipts.html`, `earn/legit-consumer-panel-rewards-reviews.html`, and `earn/walmart-cash-and-ibotta-together.html`; and Tools `/tools/grocery-rebate-and-savings-ledger.html` where natural.
- `tactics/upside-app-not-tracking-gas-cash-back.html`, Earn Publix/other Upside mentions, and Tools’ Upside card must carry no public referral code until `[VERIFY_TRACKING_URL]` is resolved with an approved affiliate URL. Do not invent a URL or publish a personal referral code.
- Normalize existing Rakuten, PrizeRebel, Ibotta, Fetch, and Amazon monetized links across Tactics, Rewards, Earn, and Tools to `rel="nofollow sponsored noopener" target="_blank"`, with inline commercial notes and FTC disclosure above the footer. Informational Ibotta terms/help links should not be converted blindly.
- Replace **all 18 Tactics Amazon search URLs**, all 3 Rewards search URLs, both Earn search URLs, and both Tools search URLs with approved direct ASIN links or remove/explicitly approve them. The registry specifically forbids generic `amazon.com/s?k=...` editorial links.
- `credit/how-to-build-credit-for-free-without-security-deposit.html`: cred.ai referral links/code `RZLGDB` and the concrete `$25 referral bonus` are outside the registry. Remove, separately approve, or rewrite without an invented/guaranteed bonus claim before migration.
- Do not add affiliate links to legal/trust, Blog archive, or Credit pages merely because they mention Ibotta/Fetch/Rakuten/Upside; these are not qualifying first-context conversion placements unless the page context is changed deliberately.

## Policy claims needing verification

These are not necessarily observed copy errors; they require current primary-source/account/location/program verification and a recorded review date before publication:

- **Walgreens:** 15-minute cancellation, exactly 72-hour auto-cancel, 2–24-hour coupon release, $10 pickup minimum, reward restoration, one-year Walgreens Cash expiration, six-month inactivity forfeiture, Spend-deal/Wallet interaction, and Register Rewards behavior.
- **Publix and ALDI:** state-specific BOGO/half-price behavior, manufacturer-plus-store stacking, coupon-per-unit limits, paper coupon/price-match rules, Twice as Nice, Ibotta/Fetch eligibility, and gift-card settlement.
- **Sam’s Club and Dollar General:** manufacturer coupon rejection, Instant Savings/Scan & Go/rebate interaction, penny-item handling, Tuesday markdown timing, 25/50/70/90% stages, shelf-price overrides, and coupon-threshold behavior.
- **Kroger:** 4x gift-card fuel points, 35-gallon limit, digital coupon limits, pickup receipt submission, substitutes, coupon/refund handling, and Upside interactions.
- **Target/Instacart:** Circle transfer/exclusions, RedCard non-application, return proration, Circle 360 fees, free-delivery thresholds, markup/fee ranges, and account/location rules.
- **Upside and receipt apps:** Upside 15¢/25¢ offers, 48-hour tracking, token/check-in rules, loyalty-discount effect; Ibotta/Fetch/Receipt Hog thresholds, receipt windows, scan limits, duplicate-rebate bans, and exact cash values.
- **CVS Rewards:** 98%/$29.40 benchmark, CRT/store-coupon versus manufacturer-coupon order, ExtraBucks/percentage-off treatment, expiration/grace periods, printing/loading/replacement behavior, returns/clawbacks, gift-card exclusions, and clearance markdown schedule.
- **GTA 6 and other future/launch content:** prices, release timing, pre-order bonus, console sharing/upgrade claims, 212 GB/storage requirements, and any stated savings.
- **Credit/cred.ai:** metal Visa/Unicorn Card, account-funding mechanics, reporting bureaus, fees/interest/overspend limits, direct-deposit referral terms, $25 reward, medical-collection thresholds, dispute timing, authorized-user scoring, and statement-close/reporting timing.
- **Tools, Downloads, and legal claims:** Ibotta $20 threshold, Walmart Cash overlap/reversal, Target Circle return clawbacks, cashback payout methods, retailer markdown/coupon variability, privacy/ad-tech vendor behavior, Amazon disclosure/pricing language, 1–2 business-day response promise, PDF/subscriber claims, and all generalized “welcome bonus” language.

## Route, metadata, and migration issues

### Metadata inventory

- Meta descriptions outside the 140–160 target include: Tactics `can-you-cancel-walgreens-curbside-order-after-coupons.html`, `can-you-stack-target-circle-offers-on-instacart-grocery-delivery.html`, `can-you-use-paper-and-digital-coupons-together-publix.html`, `did-not-pick-up-walgreens-order-what-happens.html`, `digital-coupon-not-working.html`, `does-sams-club-take-manufacturer-coupons.html`, `dollar-general-app-price-higher-at-checkout.html`, `dollar-general-penny-shopping-clearance-list.html`, `gta-6-storage-fix-best-ps5-xbox-ssd.html`, `how-to-get-gta-6-cheaper-gift-card-stacking.html`, `how-to-use-ibotta-on-kroger-pickup-receipts.html`, `kroger-pickup-substitute-item-digital-coupon-not-applied.html`, `pickup-vs-in-store-digital-coupon-rules.html`, `stretch-grocery-budget-gift-cards.html`, `walgreens-cash-rewards-hacks.html`, `walgreens-digital-coupon-not-applying-pickup-order.html`, `walgreens-register-rewards-expiration-date.html`, `walmart-digital-coupons-disappeared-from-app.html`, `when-do-walgreens-cash-rewards-expire.html`, `why-digital-coupons-fail-at-register.html`, and `why-instacart-prices-higher-than-in-store-walmart-kroger.html`; root `authors.html`, `privacy.html`, and `terms.html`; Rewards’ listed CVS pages over 160 plus `terms.html`; Earn `how-to-get-free-publix-gift-cards-legit.html`, `legit-consumer-panel-rewards-reviews.html`, `walmart-cash-and-ibotta-together.html`, `privacy.html`, `terms.html`; Credit article, `authors.html`, `privacy.html`, `terms.html`; Tools `/tools/emergency-food-water-calculator.html`, `/tools/free-grocery-price-book-template.html`, `/tools/grocery-rebate-and-savings-ledger.html`, `/tools/grocery-unit-price-calculator.html`, `/tools/index.html`, `privacy.html`, `terms.html`; and Blog/Downloads/legal root pages as specified in the section notes.
- Normalize exact length rather than blindly changing in-range values. `terms.html` is repeatedly only 61 characters; `privacy.html` and `authors.html` are commonly below range. `about.html`, `contact.html`, `editorial-guidelines.html`, `affiliate-disclosure.html`, and `deals-disclaimer.html` are generally in range.
- Add a consistent visible and structured authorship/reviewer model. Missing or incomplete markers recur on `authors.html`, `contact.html`, `about.html`, legal pages, section landings (`earn/index.html`, `/blog/`, `/tools/index.html`), `tactics/best-budget-solar-generators-power-outage.html`, `tactics/how-to-use-walgreens-cash-on-spend-deals.html`, older Tactics articles, and multiple CVS/Tools pages. Keep visible dates synchronized with JSON-LD (for example Credit’s “Updated November 2026” versus `2026-11-30`).

### Behavior and dependency preservation

- Preserve Tailwind CDN usage or deliberately replace it with compiled equivalents; all reviewed groups depend on `https://cdn.tailwindcss.com` and some use inline Tailwind configuration.
- Preserve calculator IDs and behavior: Tactics `receipts`, `rebate1`, `rebate2`; shrinkflation `old-size`, `old-price`, `new-size`, `new-price`; GTA `free-gb`; Rewards quick and full CVS calculator inputs/presets; Tools ration, ledger, price-book, CSV, localStorage, clipboard, service-worker, and newsletter behaviors.
- Preserve forms and endpoints: Brevo newsletter forms and exact field names/labels; mailto contact workflows at `contact.html`; Downloads’ Brevo POST and provider-side redirect behavior. Sanitize the Rewards calculator’s `innerHTML` interpolation.
- Preserve worked ledgers, unit-price tables, headings/anchors, JSON-LD Article/BlogPosting/FAQ/Breadcrumb/Collection/WebPage graphs, canonical URLs, disclosure/legal navigation, and `/credit/#utilization-calc` deep-link behavior.
- Preserve `/blog/` filtering/search/category hooks and runtime count; preserve `/tools/` routes and the excluded-but-linked calculator routes. Tactics count is 35 non-index pages plus 8 root legal/trust pages; Tactics `index.html` was intentionally excluded.

## Section-by-section notes

### Tactics

35 non-index Tactics pages plus 8 root legal/trust pages were reviewed. Highest-risk work is affiliate normalization/replacement, cash-versus-rebate labeling, the shrinkflation/solar fixes, 21 out-of-range meta descriptions, incomplete visible verification markers, and verification of retailer/app/GTA claims. Preserve inline calculators, forms, tables, anchors, Tailwind, disclosures, and typed affiliate behavior.

### Rewards

20 HTML pages were reviewed. Highest-risk work is the conflicting CVS 98% calculator/order-of-operations model, “$0 Out-of-Pocket” contradiction, CVS return/reward examples, eleven overlong descriptions plus short legal descriptions, missing visible author/verified markers, and registry normalization for Rakuten, PrizeRebel, Fetch, and Amazon links.

### Earn

17 HTML pages were reviewed. Highest-risk work is Fetch/Rakuten/deprecated-link replacement, first-context Ibotta/Fetch placements, point-rate/cashout contradictions, consumer-panel reward framing, weekly-offer freshness, two generic Amazon searches, and incomplete metadata on Target gift cards, section landing, and legal pages. Preserve newsletter forms, JSON-LD, and internal tool routes.

### Credit

9 HTML pages were reviewed. The primary article has no qualifying approved affiliate placement, but cred.ai referral links/code are unapproved and the $25 bonus is an unverified concrete claim. Clarify no security deposit versus required funding, remove definite score-outcome language, complete metadata, and preserve clipboard behavior, FAQ JSON-LD, and `#utilization-calc`.

### Tools

13 HTML pages were reviewed. Highest-risk work is the ledger coupon/KPI inconsistency, generic Amazon searches, pending-rebate accounting, calculator behavior/column mismatch, malformed privacy markup, and missing tool/ledger author verification. Preserve localStorage, CSV, status transitions, calculator IDs, clipboard fallback, service worker, forms, and affiliate disclosure placement.

### Blog plus requested root legal/trust pages

9 HTML pages were reviewed. The main observed defect is the stale static “14” versus 17 archive cards; preserve runtime filtering/search and set the count from `.archive-item`. Do not force affiliate links into archive/legal copy. Verify destination-page claims, metadata consistency, legal markup, and date/author/reviewer fields.

### Downloads plus specified root legal/trust pages

9 HTML pages were reviewed. The download funnel’s PDF redirect claim is not evidenced by the static source; preserve the Brevo/provider flow or correct the promise. Verify unsupported subscriber/free/no-spam and Dollar General/CVS/Walgreens claims. Preserve the sticky responsive layout, form fields, Tailwind effects, legal routes, and contact behavior.

### Legal and trust pages

8 HTML pages were reviewed. No qualifying affiliate placements should be added. Fix short `authors.html`, `privacy.html`, and `terms.html` descriptions; add consistent author/verifiedBy/date metadata; repair malformed `privacy.html` markup; preserve FTC notice, governance cross-links, JSON-LD, mailto contact form, and legal disclosures. Keep generalized partner bonus/privacy/ad-tech claims variable and verify them against actual integrations and current terms.

## Migration acceptance checklist

1. Centralize all monetized links through the typed affiliate registry; reject deprecated Fetch, non-registry URLs, generic Amazon searches, unapproved cred.ai, and unverified Upside URLs.
2. Enforce `nofollow sponsored noopener` plus `_blank`, FTC disclosure placement, and inline commercial notes.
3. Resolve cash-now versus pending/future/conditional value in every worked example and calculator label.
4. Correct identified arithmetic/copy/markup defects before route migration.
5. Complete 140–160-character metadata, visible author/date/verifiedBy fields, and synchronized JSON-LD.
6. Preserve IDs, forms, localStorage, calculators, CSV exports, deep links, structured data, filters, Tailwind-equivalent styling, and legal navigation.
7. Do not publish time-sensitive policy, offer, price, referral, payout, or program-behavior claims until externally verified and date-stamped.
