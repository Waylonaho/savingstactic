export type AffiliateRecord = {
  program: string;
  label: string;
  url: string | null;
  context: string;
  status: 'approved' | 'url-pending';
};

export const affiliates = {
  'amazon-coupon-wallet': {
    program: 'Amazon Associates',
    label: 'Nicecho 13-pocket coupon and receipt organizer',
    url: 'https://www.amazon.com/dp/B0DHH3JRLR?tag=savingstactic-20',
    context: 'Paper coupons, ExtraBucks, Register Rewards, receipt organization',
    status: 'approved',
  },
  'amazon-solar-power-station': {
    program: 'Amazon Associates',
    label: 'MARBERO M823 portable power station with solar panel',
    url: 'https://www.amazon.com/dp/B0CZDX262N?tag=savingstactic-20',
    context: 'Power outage and emergency gear guides',
    status: 'approved',
  },
  'amazon-b004164sra': {
    program: 'Amazon Associates',
    label: 'Digital kitchen scale',
    url: 'https://www.amazon.com/dp/B004164SRA?tag=savingstactic-20',
    context: 'Emergency preparation and price-book guides',
    status: 'approved',
  },
  credai: {
    program: 'Cred.ai',
    label: 'cred.ai',
    url: 'https://www.cred.ai',
    context: 'No-deposit credit builder card; sign up using Special Code RZLGDB after entering email address',
    status: 'approved',
  },
  ibotta: {
    program: 'Ibotta',
    label: 'Ibotta',
    url: 'https://ibotta.onelink.me/iUfE/8cc13c64?friend_code=jiiycks',
    context: 'Grocery rebates, receipt stacking, and eligible store receipts',
    status: 'approved',
  },
  fetch: {
    program: 'Fetch',
    label: 'Fetch',
    url: 'https://fetch.com/?referral=M9PDUJ',
    context: 'Receipt scanning and post-purchase points',
    status: 'approved',
  },
  rakuten: {
    program: 'Rakuten',
    label: 'Rakuten',
    url: 'https://www.rakuten.com/r/WAYLON40',
    context: 'Online shopping portal cashback',
    status: 'approved',
  },
  prizerebel: {
    program: 'PrizeRebel',
    label: 'PrizeRebel',
    url: 'https://www.prizerebel.com/index.php?r=1801489',
    context: 'Survey and consumer-panel reward guides',
    status: 'approved',
  },
  upside: {
    program: 'Upside',
    label: 'Upside',
    url: null,
    context:
      'Gas cashback and fuel-points comparisons; destination pending affiliate verification',
    status: 'url-pending',
  },
  'gumroad-price-book': {
    program: 'SavingsTactic Digital (Gumroad)',
    label: 'Editable price-book workbook',
    url: 'https://davidboyd13.gumroad.com/l/hcwfl',
    context: 'First-party digital product sold directly by SavingsTactic',
    status: 'approved',
  },
} satisfies Record<string, AffiliateRecord>;

export type AffiliateId = keyof typeof affiliates;
