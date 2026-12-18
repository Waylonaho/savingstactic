# SavingsTactic

SavingsTactic is a Next.js App Router publication for grocery pricing, rewards, and consumer-math tools. Editorial pages are MDX; interactive calculators are typed React components.

## Local development

```bash
npm ci
npm run dev
```

Before merging or publishing, run:

```bash
npm run check:site
npm audit --audit-level=low
npm run build
npm run check:smoke
```

`check:site` validates audited calculations, internal routes and affiliate usage, SEO metadata and structured assets, calculator/tool parity, and strict TypeScript. Run `check:smoke` after the production build; it starts the built site and checks representative content routes, redirects, robots, sitemap, Open Graph, and service-worker responses. GitHub Actions runs the same checks, dependency audit, build, and route smoke test on pushes, pull requests, and manual dispatch.

## Content and routes

MDX lives under `content/<section>/`. Each page declares its canonical legacy slug and metadata in frontmatter. The App Router renders those documents and the section/archive pages; compatibility redirects are defined in `next.config.mjs`. Check the route inventory in `migration-source-inventory.json` and the itemized route list in `AUDIT_REPORT.md` before changing a slug.

`AUDIT_SOURCE_FINDINGS.md` records policy and offer statements that still need current primary-source or account-level verification. Do not convert those findings into definite claims without checking the underlying terms and recording a review date.

## Affiliate links

All monetized links use the typed registry in `src/data/affiliates.ts` through `AffiliateLink`. Add only registry-approved destinations; keep unverified destinations pending, and do not add generic Amazon search links or unapproved referral bonuses. `AffiliateLink` adds the required sponsored attributes and a contextual commission note. The shared footer provides the site disclosure.

## Interactive tools

- `UnitPriceCalculator.tsx` supports weight, volume, count/load, and per-100-sheet comparisons, saved targets, CSV export, and legacy query parameters.
- `SavingsLedgerTool.tsx` separates checkout discounts from pending, paid, and reversed rewards and exports the ledger as CSV.
- The unit-price and rebate ledgers retain their source browser-storage keys (`savingstactic_price_book_v1` and `st_household_rebate_ledger_v1`). Data remains local to the browser unless the visitor exports it.
- `EmergencyRationCalculator.tsx` preserves the source's 1-gallon/person/day estimate and labels the calorie floor as a UI bound, not nutrition advice.
- Newsletter forms submit the original `EMAIL` field to the supplied Brevo endpoint; provider confirmation and delivery remain provider-managed.

## SEO and operational files

`scripts/check-seo.mjs` checks unique canonical URLs, description lengths, robots/sitemap/Open Graph outputs, and structured-data requirements. `scripts/check-tool-behavior.mjs` guards key calculator modes, conversions, saved-price/CSV behavior, storage keys, newsletter fields, and policy-copy regressions. `scripts/smoke-site.mjs` checks the built server's route and redirect behavior. `public/sw.js` is served at `/sw.js` and registered by the unit-price calculator.
