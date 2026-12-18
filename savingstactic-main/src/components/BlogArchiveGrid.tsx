'use client';

import Link from 'next/link';
import { useMemo, useState } from 'react';

type Item = { title: string; description: string; href: string; category: string };

export function BlogArchiveGrid({ items }: { items: Item[] }) {
  const [query, setQuery] = useState('');
  const [category, setCategory] = useState('All');
  const categories = useMemo(() => ['All', ...Array.from(new Set(items.map((item) => item.category)))], [items]);
  const filtered = useMemo(() => {
    const needle = query.trim().toLocaleLowerCase();
    return items.filter((item) => (category === 'All' || item.category === category) && (!needle || `${item.title} ${item.description} ${item.category}`.toLocaleLowerCase().includes(needle)));
  }, [items, category, query]);

  return (
    <section className="mt-6" aria-labelledby="archive-results-title">
      <div className="flex flex-wrap items-end justify-between gap-3 border-y border-ink/25 bg-white px-3 py-3">
        <div><p className="kicker">GUIDE INDEX</p><h2 id="archive-results-title" className="mt-1 font-heading text-lg font-bold tracking-editorial">{items.length} guides and tools</h2></div>
        <p className="font-mono text-[10px] text-ink/60" aria-live="polite">Showing {filtered.length} of {items.length}</p>
      </div>
      <div className="grid gap-3 border-b border-rule bg-ledger p-3 sm:grid-cols-[minmax(0,1fr)_auto]">
        <label className="field-label">Search this archive<input type="search" value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search by topic, store, or tool" /></label>
        <label className="field-label sm:min-w-48">Category<select value={category} onChange={(event) => setCategory(event.target.value)}>{categories.map((item) => <option key={item} value={item}>{item}</option>)}</select></label>
      </div>
      <div className="mt-2 border-t border-ink/25">
        {filtered.length ? filtered.map((item, index) => <Link className="article-index-row" href={item.href} key={item.href}>
          <span className="font-mono text-[10px] text-ink/55">{String(index + 1).padStart(2, '0')} / {item.category.toUpperCase()}</span>
          <span><strong className="block text-sm font-bold">{item.title}</strong><span className="mt-1 block max-w-3xl text-xs leading-relaxed text-ink/70">{item.description}</span></span>
          <span className="text-xs font-semibold text-navy">Open →</span>
        </Link>) : <p className="border-b border-rule py-5 text-sm">No matches. Clear the search or choose another category.</p>}
      </div>
    </section>
  );
}
