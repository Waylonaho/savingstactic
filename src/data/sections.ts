export const sections = [
  { slug: 'tactics', label: 'Tactics', eyebrow: '01 / TACTICS', title: 'Coupon Stacking, Shrinkflation & Store Rules', description: 'Store-specific coupon rules, checkout troubleshooting, unit-price math, and practical buying tactics.' },
  { slug: 'rewards', label: 'Rewards', eyebrow: '02 / REWARDS', title: 'ExtraBucks, Kiosks & Store Loyalty', description: 'Understand reward thresholds, coupon behavior, returns, and the register mechanics behind loyalty offers.' },
  { slug: 'earn', label: 'Earn', eyebrow: '03 / EARN', title: 'Cashback Apps, Receipts & Gift Card Promos', description: 'Compare cashback portals, receipt apps, panels, and gift-card promotions with realistic payout expectations.' },
  { slug: 'credit', label: 'Credit', eyebrow: '04 / CREDIT', title: 'Credit Building & Card Basics', description: 'Practical credit-building guidance focused on fees, deposits, and the terms that affect your total cost.' },
  { slug: 'tools', label: 'Tools', eyebrow: '05 / TOOLS', title: 'Unit Price Calculator, Rebate Ledger & Sheets', description: 'Use interactive calculators and simple ledgers to separate register cash from later rebates.' },
  { slug: 'downloads', label: 'Downloads', eyebrow: '06 / DOWNLOADS', title: 'Price Books & Printable Guides', description: 'Downloadable grocery references and worksheets for tracking comparable unit prices.' }
] as const;

export type SectionSlug = (typeof sections)[number]['slug'];
