'use client';

import Link from 'next/link';
import { useMemo, useState } from 'react';

type SearchItem = {
  title: string;
  description: string;
  href: string;
  category: string;
};

export function SectionSearch({ items }: { items: SearchItem[] }) {
  const [query, setQuery] = useState('');

  const filtered = useMemo(() => {
    const needle = query.trim().toLocaleLowerCase();
    if (!needle) return [];
    return items
      .filter((item) =>
        `${item.title} ${item.description} ${item.category}`
          .toLocaleLowerCase()
          .includes(needle)
      )
      .slice(0, 8);
  }, [items, query]);

  return (
    <div className="relative mt-5">
      <form
        className="flex border border-ink bg-white"
        onSubmit={(event) => event.preventDefault()}
        role="search"
      >
        <label className="sr-only" htmlFor="site-search">
          Search SavingsTactic
        </label>
        <input
          id="site-search"
          className="min-w-0 flex-1 border-0 bg-transparent px-3.5 py-2.5 text-sm text-ink placeholder:text-muted/70 outline-none"
          type="search"
          placeholder="Search stores, rules, cashback, or calculators..."
          value={query}
          onChange={(event) => setQuery(event.target.value)}
        />
        <button
          className="bg-ink px-5 font-mono text-[11px] font-bold uppercase tracking-wider text-white transition-colors hover:bg-forest"
          type="submit"
        >
          Search
        </button>
      </form>

      {query.trim() && (
        <div
          className="absolute left-0 right-0 z-20 mt-1 border border-ink bg-white"
          aria-live="polite"
        >
          {filtered.length ? (
            <ul className="divide-y divide-rule">
              {filtered.map((item) => (
                <li key={item.href}>
                  <Link
                    className="block px-4 py-3 transition-colors hover:bg-ledger"
                    href={item.href}
                  >
                    <span className="block font-heading text-sm font-bold text-ink">
                      {item.title}
                    </span>
                    <span className="mt-0.5 block text-xs text-muted">
                      <span className="font-mono text-[10px] uppercase tracking-wider text-forest">
                        {item.category}
                      </span>{' '}
                      · {item.description}
                    </span>
                  </Link>
                </li>
              ))}
            </ul>
          ) : (
            <p className="px-4 py-3 text-sm text-muted">
              No matching guides. Try “unit price,” “CVS,” or “Ibotta.”
            </p>
          )}
        </div>
      )}
    </div>
  );
}
