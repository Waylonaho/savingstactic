import { blogArchive } from '@/data/blogArchive';
import { getDocument, getDocRoute } from '@/lib/content';
import { BlogArchiveGrid } from './BlogArchiveGrid';

export function BlogArchiveView() {
  const items = blogArchive.flatMap((entry) => {
    if (entry.title && entry.description && entry.href) {
      return [
        {
          title: entry.title,
          description: entry.description,
          href: entry.href,
          category: entry.category
        }
      ];
    }
    const doc = getDocument(entry.section, entry.slug);
    return doc
      ? [
          {
            title: doc.title,
            description: doc.description,
            href: entry.href ?? getDocRoute(doc),
            category: entry.category
          }
        ]
      : [];
  });

  return (
    <main className="mx-auto max-w-6xl px-4 py-8 sm:px-6">
      <header className="max-w-reading border-b border-ink pb-5">
        <p className="kicker">SAVINGSTACTIC / ARCHIVE</p>
        <h1 className="mt-2 font-heading text-3xl font-bold leading-tight tracking-editorial sm:text-4xl">
          All Savings Guides, Calculators &amp; Store Rules
        </h1>
        <p className="mt-3 text-sm leading-relaxed text-ink/75">
          Search store-rule breakdowns, unit-price calculators, rebate ledgers, and cashback explainers by topic or section.
        </p>
      </header>
      <BlogArchiveGrid items={items} />
    </main>
  );
}
