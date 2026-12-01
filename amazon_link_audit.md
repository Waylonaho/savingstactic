# Repository Cleanup & Amazon Associates Link Audit

## 1. Cleanup Review Candidates (Verify Before Deleting)

- **Scripts scanned (`script/` & root):** 14
- **Script cleanup candidates:** 5
- **Workflows scanned (`.github/workflows/`):** 13
- **Workflow cleanup candidates:** 10

### Script Candidates

- `scripts/cleanup_savingstactic.py` — filename matches fix/upgrade/migration/one-off/generator pattern
- `scripts/fix_old_blog_links.py` — filename matches fix/upgrade/migration/one-off/generator pattern
- `scripts/fix_remaining_issues.py` — filename matches fix/upgrade/migration/one-off/generator pattern
- `scripts/phase3_upgrade_savingstactic.py` — filename matches fix/upgrade/migration/one-off/generator pattern
- `scripts/update_tactics_and_create_receipt_guide.py` — filename matches fix/upgrade/migration/one-off/generator pattern

### All Scanned Scripts (For Manual Review)

- `scripts/cleanup_savingstactic.py`
- `scripts/finalize_audit_fixes.py`
- `scripts/fix_old_blog_links.py`
- `scripts/fix_remaining_issues.py`
- `scripts/generate_sitemap.py`
- `scripts/google_index.py`
- `scripts/indexnow_index.py`
- `scripts/move_blog_posts.py`
- `scripts/organize_site.py`
- `scripts/phase3_upgrade_savingstactic.py`
- `scripts/publish_credit_hub.py`
- `scripts/standardize_headers_and_schema.py`
- `scripts/update_tactics_and_create_receipt_guide.py`
- `sw.js`

### Workflow Candidates

- `.github/workflows/finalize-audit-fixes.yml` — manual workflow_dispatch trigger — verify if one-time task
- `.github/workflows/fix-remaining-issues.yml` — workflow filename suggests one-off/fix/upgrade/generator task; manual workflow_dispatch trigger — verify if one-time task
- `.github/workflows/google-index.yml` — manual workflow_dispatch trigger — verify if one-time task
- `.github/workflows/link-checker.yml` — manual workflow_dispatch trigger — verify if one-time task
- `.github/workflows/phase3-upgrade.yml` — workflow filename suggests one-off/fix/upgrade/generator task; manual workflow_dispatch trigger — verify if one-time task
- `.github/workflows/publish-credit-hub.yml` — manual workflow_dispatch trigger — verify if one-time task
- `.github/workflows/run-cleanup.yml` — workflow filename suggests one-off/fix/upgrade/generator task; manual workflow_dispatch trigger — verify if one-time task
- `.github/workflows/run-dump.yml` — manual workflow_dispatch trigger — verify if one-time task
- `.github/workflows/standardize-pages.yml` — manual workflow_dispatch trigger — verify if one-time task
- `.github/workflows/update-tactics-batch.yml` — manual workflow_dispatch trigger — verify if one-time task

### All Workflows in `.github/workflows/`

- `.github/workflows/audit-amazon.yml`
- `.github/workflows/backup.yml`
- `.github/workflows/finalize-audit-fixes.yml`
- `.github/workflows/fix-remaining-issues.yml`
- `.github/workflows/google-index.yml`
- `.github/workflows/link-checker.yml`
- `.github/workflows/minify.yml`
- `.github/workflows/phase3-upgrade.yml`
- `.github/workflows/publish-credit-hub.yml`
- `.github/workflows/run-cleanup.yml`
- `.github/workflows/run-dump.yml`
- `.github/workflows/standardize-pages.yml`
- `.github/workflows/update-tactics-batch.yml`

---

## 2. Amazon Associates Link Audit

- **Total HTML files scanned:** 57
- **Pages with Amazon links/tags:** 22
- **Pages missing Amazon links/tags:** 35

### Pages With Zero Amazon Links

- `tools/index.html`
- `tactics/can-you-cancel-walgreens-curbside-order-after-coupons.html`
- `tactics/can-you-use-paper-and-digital-coupons-together-publix.html`
- `tactics/did-not-pick-up-walgreens-order-what-happens.html`
- `tactics/digital-coupon-not-working.html`
- `tactics/does-aldi-take-coupons-or-price-match.html`
- `tactics/dollar-general-app-price-higher-at-checkout.html`
- `tactics/how-do-kroger-fuel-points-work.html`
- `tactics/how-to-roll-walgreens-register-rewards.html`
- `tactics/how-to-use-walgreens-cash-on-spend-deals.html`
- `tactics/index.html`
- `tactics/kroger-digital-coupons-not-working.html`
- `tactics/publix-bogo-coupon-stacking.html`
- `tactics/upside-app-not-tracking-gas-cash-back.html`
- `tactics/walgreens-digital-coupon-not-applying-pickup-order.html`
- `tactics/walgreens-manufacturer-vs-store-register-rewards.html`
- `tactics/walgreens-register-rewards-expiration-date.html`
- `tactics/walmart-digital-coupons-disappeared-from-app.html`
- `tactics/what-happens-to-target-circle-bonus-when-you-return.html`
- `tactics/when-do-walgreens-cash-rewards-expire.html`
- `tactics/why-digital-coupons-fail-at-register.html`
- `cvs/can-you-use-cvs-extrabucks-on-gift-cards.html`
- `cvs/cvs-98-percent-rule-calculator.html`
- `cvs/cvs-digital-coupon-not-working.html`
- `cvs/cvs-extrabucks-expired-what-to-do.html`
- `cvs/cvs-extrabucks-not-printing-self-checkout.html`
- `cvs/cvs-returns-extrabucks-reversed.html`
- `cvs/how-to-get-cvs-extrabucks-back-after-refund.html`
- `cvs/index.html`
- `earn/ibotta-freebies-moneymakers-this-week.html`
- `earn/ibotta-vs-fetch-for-grocery-receipts.html`
- `earn/index.html`
- `earn/receipt-apps-vs-consumer-panels.html`
- `earn/target-circle-360-vs-free-target-circle.html`
- `earn/walmart-cash-and-ibotta-together.html`

### Pages With Existing Amazon Links

- `tools/emergency-food-water-calculator.html` (12 match(es))
- `tools/free-grocery-price-book-template.html` (6 match(es))
- `tools/grocery-rebate-and-savings-ledger.html` (4 match(es))
- `tools/grocery-unit-price-calculator.html` (4 match(es))
- `tactics/best-budget-solar-generators-power-outage.html` (8 match(es))
- `tactics/best-receipt-scanning-apps-stacked.html` (2 match(es))
- `tactics/does-sams-club-take-manufacturer-coupons.html` (4 match(es))
- `tactics/dollar-general-penny-shopping-clearance-list.html` (2 match(es))
- `tactics/gta-6-storage-fix-best-ps5-xbox-ssd.html` (12 match(es))
- `tactics/how-to-calculate-shrinkflation.html` (6 match(es))
- `tactics/how-to-get-gta-6-cheaper-gift-card-stacking.html` (6 match(es))
- `tactics/pickup-vs-in-store-digital-coupon-rules.html` (2 match(es))
- `tactics/stretch-grocery-budget-gift-cards.html` (4 match(es))
- `tactics/walgreens-cash-rewards-hacks.html` (4 match(es))
- `cvs/cvs-clearance-markdown-schedule.html` (2 match(es))
- `cvs/cvs-coupon-center-not-printing.html` (2 match(es))
- `cvs/cvs-extrabucks-hacks.html` (2 match(es))
- `cvs/cvs-extracare-vs-walgreens-rewards.html` (2 match(es))
- `cvs/do-cvs-coupons-count-toward-extrabucks-spend-deals.html` (2 match(es))
- `earn/how-to-get-free-publix-gift-cards-legit.html` (2 match(es))
- `earn/how-to-get-free-target-gift-cards-target-circle.html` (2 match(es))
- `earn/legit-consumer-panel-rewards-reviews.html` (2 match(es))
