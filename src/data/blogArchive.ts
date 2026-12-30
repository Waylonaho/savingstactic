export type BlogArchiveLink = {
  section: string;
  slug: string;
  category: string;
  href?: string;
  title?: string;
  description?: string;
};

export const blogArchive: BlogArchiveLink[] = [
  { section: 'tools', slug: 'grocery-unit-price-calculator.html', category: 'Tools' },
  { section: 'tools', slug: 'grocery-rebate-and-savings-ledger.html', category: 'Tools' },
  { section: 'tactics', slug: 'pickup-vs-in-store-digital-coupon-rules.html', category: 'Tactics' },
  { section: 'rewards', slug: 'cvs-extrabucks-hacks.html', category: 'Rewards' },
  { section: 'rewards', slug: 'do-cvs-coupons-count-toward-extrabucks-spend-deals.html', category: 'Rewards' },
  { section: 'rewards', slug: 'cvs-clearance-markdown-schedule.html', category: 'Rewards' },
  { section: 'rewards', slug: 'cvs-extracare-vs-walgreens-rewards.html', category: 'Rewards' },
  { section: 'rewards', slug: 'cvs-extrabucks-expired-what-to-do.html', category: 'Rewards' },
  { section: 'tactics', slug: 'walgreens-cash-rewards-hacks.html', category: 'Tactics', href: '/tactics/walgreens-cash-rewards-hacks.html' },
  { section: 'tactics', slug: 'stretch-grocery-budget-gift-cards.html', category: 'Tactics' },
  { section: 'earn', slug: 'walmart-cash-and-ibotta-together.html', category: 'Earn', href: '/earn/walmart-cash-and-ibotta-together.html' },
  { section: 'credit', slug: 'how-to-build-credit-for-free-without-security-deposit.html', category: 'Credit' },
  { section: 'credit', slug: 'no-deposit-credit-builders-compared.html', category: 'Credit' },
  { section: 'credit', slug: '', category: 'Credit', href: '/credit/#utilization-calc', title: 'Credit Utilization & Paydown Calculator', description: 'Estimate utilization and the paydown needed to reach common percentage targets.' }
];
