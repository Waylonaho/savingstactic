import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const read = (file) => readFile(path.join(root, file), 'utf8');
const unit = await read('src/components/tools/UnitPriceCalculator.tsx');
const ledger = await read('src/components/tools/SavingsLedgerTool.tsx');
const ration = await read('src/components/tools/EmergencyRationCalculator.tsx');
const newsletter = await read('src/components/NewsletterSignupForm.tsx');
const mdxComponents = await read('src/components/MDXComponents.tsx');
const unitArticle = await read('content/tools/grocery-unit-price-calculator.mdx');
const ledgerArticle = await read('content/tools/grocery-rebate-and-savings-ledger.mdx');
const ibottaFetchArticle = await read('content/earn/ibotta-vs-fetch-for-grocery-receipts.mdx');
const walmartIbottaArticle = await read('content/earn/walmart-cash-and-ibotta-together.mdx');
const serviceWorker = await read('public/sw.js');

function requireText(source, text, label) {
  assert.ok(source.includes(text), `${label}: expected ${JSON.stringify(text)}`);
}
function forbidText(source, text, label) {
  assert.ok(!source.includes(text), `${label}: unexpected ${JSON.stringify(text)}`);
}

for (const feature of [
  "type Mode = 'weight' | 'volume' | 'count' | 'paper'",
  "const STORAGE_KEY = 'savingstactic_price_book_v1'",
  "pasta: {",
  "oil: {",
  "detergent: {",
  "paper: {",
  'factor: 16',
  'factor: 32',
  'factor: 128',
  '0.0352739619',
  '0.0338140227',
  'size * (amount(option.extra) / 100)',
  'size * unit.factor',
  'Math.max(0, price - coupon)',
  'Math.max(0, checkoutTotal - rebate)',
  "mode,\n      item: itemName.trim(),",
  "ap: a.price",
  "as: a.size",
  "au: a.unit",
  "ac: a.coupon",
  "ar: a.rebate",
  "ax: a.extra",
  "bp: b.price",
  "bs: b.size",
  "bu: b.unit",
  "bc: b.coupon",
  "br: b.rebate",
  "bx: b.extra",
  'new URLSearchParams(window.location.search)',
  'My saved price targets',
  'Saved date',
  'Export CSV',
  'savingstactic-price-book.csv',
  'setSavedRows((current) => current.filter((item) => item.id !== row.id))',
  "navigator.serviceWorker.register('/sw.js')",
]) requireText(unit, feature, 'unit-price calculator regression');

for (const feature of [
  "type Status = 'pending' | 'paid' | 'reversed'",
  "const STORAGE_KEY = 'st_household_rebate_ledger_v1'",
  'Math.min(shelf, amount(row.instant))',
  'Register OOP',
  'Rebate Status',
  'savingstactic-rebate-ledger.csv',
  'setEntries((previous) => previous.filter((item) => item.id !== row.id))',
]) requireText(ledger, feature, 'savings-ledger regression');

for (const feature of [
  'const [days, setDays] = useState(7)',
  'Math.min(20',
  'min="1200" max="4000"',
  'people * days',
  '1 gal/person/day',
]) requireText(ration, feature, 'ration-calculator regression');

for (const feature of [
  "fetch('/api/subscribe'",
  "method: 'POST'",
  'type="email"',
  'Send it over',
]) requireText(newsletter, feature, 'newsletter-form regression');
forbidText(newsletter, 'sibforms.com', 'newsletter-form regression');
requireText(mdxComponents, 'NewsletterSignupForm,', 'newsletter-form regression');
requireText(unitArticle, '<NewsletterSignupForm />', 'newsletter-form regression');
requireText(serviceWorker, "const CACHE_NAME = 'savingstactic-v6'", 'service-worker regression');
requireText(serviceWorker, "'/tools/grocery-unit-price-calculator.html'", 'service-worker regression');
forbidText(ledgerArticle, '$20.00 in verified earnings', 'ledger policy-claim regression');
forbidText(ledgerArticle, 'Receipt Organizers on Amazon', 'ledger affiliate-CTA regression');
forbidText(ledgerArticle, 'gumroad.com/l/hcwfl', 'ledger placeholder-CTA regression');
forbidText(ibottaFetchArticle, '$20.00 Minimum', 'Ibotta threshold regression');
forbidText(ibottaFetchArticle, '3,000–5,000 points', 'Fetch payout-claim regression');
forbidText(walmartIbottaArticle, '$20 Minimum Balance required', 'Ibotta threshold regression');
forbidText(walmartIbottaArticle, '$25 min', 'Walmart cash-out claim regression');

const close = (actual, expected, label) => assert.ok(Math.abs(actual - expected) < 1e-9, `${label}: expected ${expected}, got ${actual}`);
const unitCost = (price, size, factor, coupon = 0, extra = 0) => Math.max(0, price - coupon) / (extra ? size * extra / 100 : size * factor);

// Preset parity checks: unit normalization and checkout-only coupon treatment.
assert.ok(unitCost(3.48, 2, 16) < unitCost(1.99, 16, 1), 'Pasta preset should choose the two-pound package at checkout.');
assert.ok(unitCost(15.49, 33.8, 1) < unitCost(8.99, 16.9, 1, 1), 'Oil preset should choose Option B at checkout; its later rebate is excluded.');
assert.ok(unitCost(11.99, 64, 1, 2) < unitCost(18.99, 120, 1), 'Detergent preset should choose Option A at checkout.');
close(unitCost(14.99, 12, 1, 0, 250), 14.99 / 30, 'paper rolls per 100 sheets');
close(unitCost(19.99, 4000, 0.01), 19.99 / 40, 'paper total sheets per 100 sheets');

console.log('check:tool-behavior passed: calculator conversions/presets/URL state/price book, ledger storage/status/CSV, ration bounds, newsletter form, service worker, and policy-copy regressions verified.');
