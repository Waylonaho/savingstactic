import Link from 'next/link';
import { getAllDocuments, getDocRoute, getSectionDocuments } from '@/lib/content';
import { sections } from '@/data/sections';
import { SectionSearch } from './SectionSearch';

const custom = {
  blog: {
    title: 'All Savings Guides, Calculators & Store Rules',
    description:
      'Browse the complete SavingsTactic archive by store, topic, and tool. Search titles or open any guide to see the exact rules and worked math.'
  }
};

export function SectionIndexView({ slug }: { slug: string }) {
  const section = sections.find((item) => item.slug === slug);
  const docs =
    slug === 'blog'
      ? getAllDocuments().filter((doc) => doc.section !== 'legal')
      : getSectionDocuments(slug);

  const title =
    section?.title ??
    custom[slug as keyof typeof custom]?.title ??
    'SavingsTactic Guides';
  const description =
    section?.description ??
    custom[slug as keyof typeof custom]?.description ??
    'Plain-English guides, calculators, and reference material from SavingsTactic.';

  const searchItems = docs.map((doc) => ({
    title: doc.title,
    description: doc.description,
    href: getDocRoute(doc),
    category: doc.section
  }));

  return (
    <div className="mx-auto max-w-6xl px-4 py-10 sm:px-6 sm:py-12">
      <header className="max-w-reading border-b border-ink pb-6">
        <p className="kicker">{section?.eyebrow ?? 'SAVINGSTACTIC / ARCHIVE'}</p>
        <h1 className="mt-2 font-heading text-3xl font-bold leading-tight tracking-editorial sm:text-4xl">
          {title}
        </h1>
        <p className="mt-3 text-base leading-relaxed text-muted">{description}</p>
      </header>

      {slug === 'blog' && (
        <div className="max-w-2xl">
          <SectionSearch items={searchItems} />
        </div>
      )}

      {slug === 'downloads' && (
        <div className="mt-6 grid gap-3 border-b border-rule pb-6 sm:grid-cols-2">
          <Download
            href="/downloads/2026-grocery-price-book-coupon-stacking-cheat-sheet.pdf"
            title="2026 Grocery Price Book & Coupon-Stacking Cheat Sheet"
          />
          <Download
            href="/downloads/cheat-sheet.pdf"
            title="Grocery Cheat Sheet PDF"
          />
        </div>
      )}

      <div className="mt-8 border-t border-ink">
        {docs.length ? (
          docs.map((doc, index) => (
            <Link
              key={doc.slug}
              href={getDocRoute(doc)}
              className="group grid grid-cols-1 gap-2 border-b border-rule py-5 transition-colors hover:bg-ledger sm:grid-cols-[120px_1fr_auto] sm:items-baseline sm:gap-6 sm:px-3"
            >
              <span className="font-mono text-[10px] font-bold uppercase tracking-wider text-muted">
                {String(index + 1).padStart(2, '0')} / {doc.section}
              </span>
              <span>
                <strong className="block font-heading text-base font-bold tracking-editorial text-ink group-hover:text-forest">
                  {doc.title}
                </strong>
                <span className="mt-1 block max-w-3xl text-sm leading-relaxed text-muted">
                  {doc.description}
                </span>
              </span>
              <span className="font-mono text-xs font-bold text-forest">
                Open →
              </span>
            </Link>
          ))
        ) : (
          <p className="border-b border-rule py-6 text-sm text-muted">
            No articles are published in this section yet.
          </p>
        )}
      </div>
    </div>
  );
}

function Download({ href, title }: { href: string; title: string }) {
  return (
    <a
      className="flex items-center justify-between gap-3 border border-ink bg-white px-4 py-3.5 text-sm font-bold text-ink transition-colors hover:bg-ledger"
      href={href}
      download
    >
      <span>{title}</span>
      <span className="font-mono text-[11px] font-bold text-forest">PDF ↓</span>
    </a>
  );
}
