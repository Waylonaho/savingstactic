import Link from 'next/link';
import { sections } from '@/data/sections';

const descriptions: Record<string, string> = {
  tactics: 'Coupon stacking, shrinkflation math, checkout rules, and smarter everyday buys.',
  rewards: 'Store loyalty mechanics, spend thresholds, returns, and receipt diagnostics.',
  earn: 'Cashback apps, receipt points, gift-card offers, and realistic payout math.',
  credit: 'Credit-building basics focused on fees, deposits, and utilization trade-offs.',
  tools: 'Unit-price math, rebate tracking, and interactive household calculators.',
  downloads: 'Printable checklists and grocery price-book reference sheets.'
};

export function SectionGrid() {
  return (
    <section aria-labelledby="section-grid-title">
      <div className="flex flex-wrap items-end justify-between gap-2 border-b border-ink pb-3">
        <div>
          <p className="kicker">Browse the Manual</p>
          <h2
            id="section-grid-title"
            className="mt-1 font-heading text-2xl font-bold tracking-editorial"
          >
            Six core sections. Zero filler.
          </h2>
        </div>
        <p className="text-xs text-muted">Start with the rule, then check the math.</p>
      </div>

      <div className="grid grid-cols-1 border-b border-rule sm:grid-cols-2">
        {sections.map((section, idx) => {
          const isOdd = idx % 2 === 0;
          return (
            <Link
              key={section.slug}
              href={`/${section.slug}`}
              className={`group flex flex-col items-start border-b border-rule py-6 transition-colors hover:bg-ledger ${
                isOdd ? 'sm:border-r sm:pr-8' : 'sm:pl-8'
              }`}
            >
              <span className="font-mono text-[10px] font-bold uppercase tracking-[0.09em] text-muted">
                {section.eyebrow}
              </span>
              <h3 className="mt-2 font-heading text-lg font-bold tracking-editorial text-ink group-hover:text-forest">
                {section.title}
              </h3>
              <p className="mt-1.5 max-w-prose text-sm leading-relaxed text-muted">
                {descriptions[section.slug]}
              </p>
              <span className="mt-4 font-mono text-xs font-bold text-forest underline decoration-forest/30 underline-offset-4 group-hover:decoration-forest">
                Open section →
              </span>
            </Link>
          );
        })}
      </div>
    </section>
  );
}
