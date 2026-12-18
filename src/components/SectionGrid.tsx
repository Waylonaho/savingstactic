import Link from 'next/link';
import { sections } from '@/data/sections';

const descriptions: Record<string, string> = {
  tactics: 'Coupon stacking, shrinkflation, checkout rules, and smarter everyday buys.',
  rewards: 'Store loyalty mechanics, reward thresholds, returns, and coupon fixes.',
  earn: 'Cashback apps, receipt points, gift-card offers, and realistic payout rules.',
  credit: 'Credit-building basics with attention to fees, deposits, and trade-offs.',
  tools: 'Unit-price math, rebate tracking, and interactive calculators.',
  downloads: 'Printable checklists and grocery price-book references.'
};

export function SectionGrid() {
  return (
    <section aria-labelledby="section-grid-title" className="mt-10">
      <div className="flex flex-wrap items-end justify-between gap-2 border-b border-ink pb-2">
        <h2 id="section-grid-title" className="font-mono text-xs font-bold uppercase tracking-[0.08em]">Explore by section — 6 core areas</h2>
        <p className="text-xs text-ink/60">Start with the rule, then check the math.</p>
      </div>
      <div className="section-grid grid grid-cols-1 sm:grid-cols-2">
        {sections.map((section) => (
          <Link className="section-index-item group" href={`/${section.slug}/`} key={section.slug}>
            <span className="font-mono text-[10px] uppercase tracking-[0.08em] text-ink/55">{section.eyebrow}</span>
            <h3 className="mt-1 text-sm font-bold text-ink group-hover:text-navy">{section.title}</h3>
            <p className="mt-1 max-w-prose text-xs leading-relaxed text-ink/75">{descriptions[section.slug]}</p>
            <span className="mt-2 inline-block text-xs font-semibold text-navy">Open section →</span>
          </Link>
        ))}
      </div>
    </section>
  );
}
