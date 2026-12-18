import Link from 'next/link';
import { getAllDocuments, getDocRoute, getSectionDocuments } from '@/lib/content';
import { sections } from '@/data/sections';
import { SectionSearch } from './SectionSearch';

const custom = {
  blog: { title: 'All Savings Guides, Calculators & Store Rules', description: 'Browse the full SavingsTactic archive by store, topic, and tool. Search titles or open a guide to see its rules and calculations.' }
};

export function SectionIndexView({ slug }: { slug: string }) {
  const section = sections.find((item) => item.slug === slug);
  const docs = slug === 'blog' ? getAllDocuments().filter((doc) => doc.section !== 'legal') : getSectionDocuments(slug);
  const title = section?.title ?? custom[slug as keyof typeof custom]?.title ?? 'SavingsTactic Guides';
  const description = section?.description ?? custom[slug as keyof typeof custom]?.description ?? 'Guides, tools, and reference material from SavingsTactic.';
  const searchItems = docs.map((doc) => ({ title: doc.title, description: doc.description, href: getDocRoute(doc), category: doc.section }));
  return (
    <div className="mx-auto max-w-6xl px-4 py-8 sm:px-6">
      <header className="max-w-reading border-b border-ink pb-5">
        <p className="kicker">{section?.eyebrow ?? 'SAVINGSTACTIC / ARCHIVE'}</p>
        <h1 className="mt-2 font-heading text-3xl font-bold leading-tight tracking-editorial sm:text-4xl">{title}</h1>
        <p className="mt-3 text-sm leading-relaxed text-ink/75">{description}</p>
      </header>
      {slug === 'blog' && <SectionSearch items={searchItems} />}
      {slug === 'downloads' && <div className="mt-5 grid gap-3 border-b border-rule pb-5 sm:grid-cols-2">
        <Download href="/downloads/2026-grocery-price-book-coupon-stacking-cheat-sheet.pdf" title="2026 Grocery Price Book & Coupon-Stacking Cheat Sheet" />
        <Download href="/downloads/cheat-sheet.pdf" title="Grocery Cheat Sheet PDF" />
      </div>}
      <div className="mt-6 border-t border-ink">
        {docs.length ? docs.map((doc, index) => <Link className="article-index-row" href={getDocRoute(doc)} key={doc.slug}>
          <span className="font-mono text-[10px] text-ink/55">{String(index + 1).padStart(2, '0')} / {doc.section.toUpperCase()}</span>
          <span><strong className="block text-sm font-bold">{doc.title}</strong><span className="mt-1 block max-w-3xl text-xs leading-relaxed text-ink/70">{doc.description}</span></span>
          <span className="text-xs font-semibold text-navy">Open →</span>
        </Link>) : <p className="border-b border-rule py-5 text-sm">No articles are published in this section yet.</p>}
      </div>
    </div>
  );
}

function Download({ href, title }: { href: string; title: string }) {
  return <a className="flex items-center justify-between gap-3 border border-rule bg-white px-4 py-3 text-sm font-semibold hover:bg-ledger" href={href} download><span>{title}</span><span className="font-mono text-[10px] text-navy">PDF ↓</span></a>;
}
