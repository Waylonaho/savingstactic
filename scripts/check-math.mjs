import fs from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';

const root = process.cwd();
const contentRoot = path.join(root, 'content');
const errors = [];
function walk(dir) {
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const file = path.join(dir, entry.name);
    return entry.isDirectory() ? walk(file) : entry.name.endsWith('.mdx') ? [file] : [];
  });
}
function requireText(file, terms, label) {
  const text = fs.readFileSync(path.join(root, file), 'utf8');
  for (const term of terms) if (!text.includes(term)) errors.push(`${label}: expected “${term}” in ${file}`);
  return text;
}
const files = walk(contentRoot);
for (const file of files) {
  const parsed = matter(fs.readFileSync(file, 'utf8'));
  const relative = path.relative(root, file);
  const description = parsed.data.description;
  if (typeof description !== 'string' || description.length < 140 || description.length > 160) {
    errors.push(`${relative}: description must be 140–160 characters (found ${typeof description === 'string' ? description.length : 'missing'})`);
  }
  for (const field of ['title', 'section', 'slug', 'datePublished', 'dateModified', 'author', 'verifiedBy', 'canonicalUrl']) {
    if (typeof parsed.data[field] !== 'string' || !parsed.data[field].trim()) errors.push(`${relative}: missing required frontmatter field ${field}`);
  }
  if (typeof parsed.data.readTime !== 'number' || parsed.data.readTime < 1) errors.push(`${relative}: invalid readTime`);
  if (typeof parsed.data.hasAffiliateLinks !== 'boolean') errors.push(`${relative}: hasAffiliateLinks must be boolean`);
}

const receipt = JSON.parse(fs.readFileSync(path.join(root, 'src/data/home-receipt.json'), 'utf8'));
const round = (n) => Math.round((n + Number.EPSILON) * 100) / 100;
const registerDue = round(receipt.shelfPrice - receipt.storeCoupon);
const netAfterReward = round(registerDue - receipt.rebate);
const unitPrice = round(netAfterReward / receipt.quantity);
if (registerDue !== 15.49 || netAfterReward !== 12.74 || unitPrice !== 0.21) {
  errors.push(`Home receipt arithmetic mismatch: got register ${registerDue}, net ${netAfterReward}, unit ${unitPrice}`);
}
const receiptComponent = fs.readFileSync(path.join(root, 'src/components/ReceiptCard.tsx'), 'utf8');
for (const [label, value] of [['register due', 'shelfPrice - receipt.storeCoupon'], ['net after reward', 'registerDue - receipt.rebate'], ['unit price', 'netCost / receipt.quantity']]) {
  if (!receiptComponent.includes(value)) errors.push(`Home receipt card is missing the audited ${label} expression (${value})`);
}

// Only live MDX articles are asserted here. Retired URLs (Walgreens curbside cancel,
// stacked receipt apps, solar generators, Walgreens cash-on-spend) redirect via
// vercel.json / next.config.mjs and have no MDX math to verify.
requireText('content/tactics/does-sams-club-take-manufacturer-coupons.mdx', [
  '| Shelf total (60 oz) | $12.00 |',
  '| Instant Savings | −$0.50 |',
  '| **Register cash due (before tax)** | **$11.50** |',
  '| Eligible app rebates (conditional) | −$1.80 |',
  '| **Estimated net cost, if paid** | **$9.70** |'
], 'Sam’s Club math');
requireText('content/tactics/how-to-use-ibotta-on-kroger-pickup-receipts.mdx', [
  '| Shelf price | $25.00 |',
  '| Kroger sale / digital coupon (`ecpn`) | −$4.00 |',
  '| **Register cash due (before tax)** | **$21.00** |',
  '| Eligible Ibotta rebate | −$2.00 |',
  '| **Estimated net cost, if approved** | **$19.00** |'
], 'Kroger pickup math');
requireText('content/tactics/stretch-grocery-budget-gift-cards.mdx', [
  '| **1. Store sales & coupons** | $150.00 | −$32.00 | **$118.00** |',
  '| **2. Discounted gift card (8% off)** | $118.00 face value | −$9.44 | **$108.56** |',
  '| **3. Receipt rebates (conditional)** | $108.56 net | −$7.50 | **$101.06** |'
], 'Gift-card cash/reward math');
requireText('content/tactics/target-circle-360-delivery-fees-and-digital-coupons.mdx', [
  'Suppose you order **$40.00** in household staples, clip a **$5.00** Target Circle store coupon, and tip **$6.00**:',
  '**Due at checkout:** `$40.00 − $5.00 + $6.00 tip = $41.00`',
  'your register bill today is still **$41.00**'
], 'Target Circle example math');
requireText('content/tactics/does-aldi-take-coupons-or-price-match.mdx', [
  '| ALDI shelf price | $3.99 |',
  '| **Register cash due (before tax)** | **$3.99** |',
  '| Eligible <AffiliateLink id="ibotta" label="Ibotta" /> rebate | −$0.50 |',
  '| **Estimated net cost, if approved** | **$3.49** |'
], 'ALDI checkout and conditional rebate math');
requireText('content/tactics/dollar-general-penny-shopping-clearance-list.mdx', [
  '| Markdown Stage | Example on a $4.99 Item |',
  '| **Penny stage** | **$0.01** |',
  '*Exact percentages and timing vary by store, region, and reset schedule.*'
], 'Dollar General markdown qualification');
requireText('content/rewards/cvs-98-percent-rule-calculator.mdx', [
  'though not a guaranteed corporate floor on every promotion',
  '98% arithmetic is **`$29.40`**',
  'keep checkout cash separate from future ExtraBucks rewards'
], 'CVS threshold qualification');
requireText('content/tools/emergency-food-water-calculator.mdx', ['total food calories'], 'Emergency calculator copy');
requireText('content/tools/free-grocery-price-book-template.mdx', ['a 24 oz box at `$4.80` costs **`$0.20/oz`**', 'a 32 oz box at `$5.76` costs **`$0.18/oz`**'], 'Price-book unit math');

const stalePatterns = [
  /\$12\.00\s*Shelf Price\s*[−-]\s*\$2\.00\s*Store\/Digital Promo\s*[−-]\s*\$1\.50\s*Rebate\s*=\s*\$8\.50/i,
  /\|\s*Reward\s*\/\s*Rebate\s*\|\s*\+\$3\.00\s*\|/i,
  /\$9\.96 out of pocket/i,
  /\$0 Out-of-Pocket/i,
  /\$25 referral bonus/i
];
for (const file of files) {
  const text = fs.readFileSync(file, 'utf8');
  for (const pattern of stalePatterns) if (pattern.test(text)) errors.push(`${path.relative(root, file)} still contains audited stale copy matching ${pattern}`);
}

if (errors.length) {
  console.error(`check:math failed (${errors.length} issue${errors.length === 1 ? '' : 's'}):`);
  for (const error of errors) console.error(`- ${error}`);
  process.exitCode = 1;
} else {
  console.log(`check:math passed: ${files.length} MDX pages, descriptions, home receipt, and audited examples verified.`);
}
