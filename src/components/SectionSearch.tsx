'use client';

import Link from 'next/link';
import { useMemo, useState } from 'react';

type SearchItem = { title: string; description: string; href: string; category: string };
export function SectionSearch({ items }: { items: SearchItem[] }) {
  const [query, setQuery] = useState('');
  const filtered = useMemo(() => {
    const needle = query.trim().toLocaleLowerCase();
    if (!needle) return [];
    return items.filter((item) => `${item.title} ${item.description} ${item.category}`.toLocaleLowerCase().includes(needle)).slice(0, 8);
  }, [items, query]);
  return (
    <div className="relative mt-5">
      <form className="flex border border-ink/65 bg-white" onSubmit={(event) => event.preventDefault()} role="search">
        <label className="sr-only" htmlFor="site-search">Search SavingsTactic</label>
        <input id="site-search" className="min-w-0 flex-1 border-0 bg-transparent px-3 py-2 text-xs outline-none" type="search" placeholder="Search sections, ExtraBucks, tools, shrinkflation…" value={query} onChange={(event) => setQuery(event.target.value)} />
        <button className="bg-ink px-4 text-[10px] font-bold uppercase tracking-wide text-white hover:bg-navy" type="submit">Filter</button>
      </form>
      {query.trim() && <div className="absolute left-0 right-0 z-20 mt-1 border border-rule bg-white shadow-sm" aria-live="polite">
        {filtered.length ? <ul className="divide-y divide-rule">{filtered.map((item) => <li key={item.href}><Link className="block px-3 py-2 hover:bg-ledger" href={item.href}><span className="block text-xs font-bold">{item.title}</span><span className="block text-[10px] text-ink/60">{item.category} · {item.description}</span></Link></li>)}</ul> : <p className="px-3 py-3 text-xs">No matching guides. Try “unit price,” “CVS,” or “pickup.”</p>}
      </div>}
    </div>
  );
}
