export type BlogArchiveLink = {
  section: string;
  slug: string;
  category: string;
  href?: string;
  title?: string;
  description?: string;
};

export const blogArchive: BlogArchiveLink[] = [
  { section: 'tactics', slug: 'best-receipt-scanning-apps-stacked.html', category: 'Tactics' },
  { section: 'tactics', slug: 'gta-6-storage-fix-best-ps5-xbox-ssd.html', category: 'Tactics' },
  { section: 'tactics', slug: 'how-to-get-gta-6-cheaper-gift-card-stacking.html', category: 'Tactics' },
  { section: 'tools', slug: 'grocery-unit-price-calculator.html', category: 'Tools' },
  { section: 'tools', slug: 'grocery-rebate-and-savings-ledger.html', category: 'Tools' },
  { section: 'tactics', slug: 'pickup-vs-in-store-digital-coupon-rules.html', category: 'Tactics' },
  { section: 'rewards', slug: 'cvs-extrabucks-hacks.html', category: 'Rewards' },
  { section: 'rewards', slug: 'do-cvs-coupons-count-toward-extrabucks-spend-deals.html', category: 'Rewards' },
  { section: 'rewards', slug: 'cvs-clearance-markdown-schedule.html', category: 'Rewards' },
  { section: 'rewards', slug: 'cvs-extracare-vs-walgreens-rewards.html', category: 'Rewards' },
  { section: 'rewards', slug: 'cvs-extrabucks-not-printing-self-checkout.html', category: 'Rewards' },
  { section: 'rewards', slug: 'cvs-extrabucks-expired-what-to-do.html', category: 'Rewards' },
  { section: 'tactics', slug: 'how-to-use-walgreens-cash-on-spend-deals.html', category: 'Tactics', href: '/tactics/walgreens-cash-spend-deals-rules.html' },
  { section: 'tactics', slug: 'stretch-grocery-budget-gift-cards.html', category: 'Tactics' },
  { section: 'earn', slug: 'walmart-cash-and-ibotta-together.html', category: 'Earn', href: '/earn/walmart-cash-vs-ibotta-stacking-rules.html' },
  { section: 'credit', slug: 'how-to-build-credit-for-free-without-security-deposit.html', category: 'Credit' },
  { section: 'credit', slug: '', category: 'Credit', href: '/credit/#utilization-calc', title: 'Credit Utilization & Paydown Calculator', description: 'Estimate utilization and the paydown needed to reach common percentage targets.' }
];
