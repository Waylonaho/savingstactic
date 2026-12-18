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

requireText('content/tactics/can-you-cancel-walgreens-curbside-order-after-coupons.mdx', [
  '| Register cash due, before tax | $18.00 |',
  '| Potential rebate | -$3.00 |',
  '| Estimated later net, if paid | $15.00 |'
], 'Walgreens checkout/rebate math');
requireText('content/tactics/does-sams-club-take-manufacturer-coupons.mdx', [
  '| Shelf total, 60 oz | $12.00 |',
  '| Instant store coupon | -$0.50 |',
  '| Register cash due, before tax | $11.50 |',
  '| Potential post-purchase rebates | Up to -$1.80 |',
  '| Estimated later net, if paid | $9.70 |'
], 'Sam’s Club math');
requireText('content/tactics/how-to-use-ibotta-on-kroger-pickup-receipts.mdx', [
  '| Register cash due, before tax | $21.00 |',
  '| Potential Ibotta rebate | -$2.00 |',
  '| Estimated later net, if paid | $19.00 |'
], 'Kroger pickup math');
requireText('content/tactics/best-receipt-scanning-apps-stacked.mdx', [
  '| Register cash due, before tax | $4.74 |',
  '| Potential Ibotta rebate | Up to -$0.50 |',
  '| Estimated Fetch points value | Up to -$0.10 |',
  '| Estimated later net, if both clear | $4.14 |'
], 'Receipt-app math');
requireText('content/tactics/stretch-grocery-budget-gift-cards.mdx', [
  '$150.00 shelf total → $118.00 due at checkout',
  '$118.00 face value → $108.56 gift-card purchase price',
  'full $7.50 in eligible cashback',
  '$101.06'
], 'Gift-card cash/reward math');
requireText('content/tactics/target-circle-360-delivery-fees-and-digital-coupons.mdx', [
  '$12.00 item subtotal less a $2.00 store coupon leaves $10.00 due at checkout',
  'separate $1.50 app reward',
  'estimated net $8.50'
], 'Target Circle example math');
requireText('content/tactics/does-aldi-take-coupons-or-price-match.mdx', [
  'Register Cash Due                 $3.49',
  'Potential App Rebate              -$0.30',
  'Estimated Later Net (if approved) $3.19'
], 'ALDI checkout and conditional rebate math');
requireText('content/tactics/best-budget-solar-generators-power-outage.mdx', [
  '1,508 ÷ 0.85',
  'about 1,774Wh'
], 'Solar inverter-loss math');
requireText('content/tactics/dollar-general-penny-shopping-clearance-list.mdx', [
  'Illustrative only—not a universal Dollar General markdown schedule',
  'off the original $4.99 shelf price'
], 'Dollar General markdown qualification');
requireText('content/rewards/cvs-98-percent-rule-calculator.mdx', [
  'not a guaranteed CVS rule',
  'percentage arithmetic only',
  'does not establish which coupons count'
], 'CVS threshold qualification');
requireText('content/tools/emergency-food-water-calculator.mdx', ['estimate household calorie and water quantities'], 'Emergency calculator copy');
requireText('content/tools/free-grocery-price-book-template.mdx', ['$4.80 costs $0.20 per oz', '$5.76 costs $0.18 per oz'], 'Price-book unit math');

const stalePatterns = [
  /\$12\.00\s*Shelf Price\s*[−-]\s*\$2\.00\s*Store\/Digital Promo\s*[−-]\s*\$1\.50\s*Rebate\s*=\s*\$8\.50/i,
  /\|\s*Reward\s*\/\s*Rebate\s*\|\s*\+\$3\.00\s*\|/i,
  /\$9\.96 out of pocket/i,
  /\$0 Out-of-Pocket/i,
  /RZLGDB|\$25 referral bonus/i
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
