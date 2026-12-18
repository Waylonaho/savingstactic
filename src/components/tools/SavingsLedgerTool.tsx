'use client';

import { useEffect, useMemo, useState } from 'react';

type Status = 'pending' | 'paid' | 'reversed';
type Entry = { id: number; store: string; item: string; shelf: string; instant: string; rebate: string; status: Status };
type LegacyEntry = Partial<Entry> & { status?: string; coupon?: string | number; shelf?: string | number; rebate?: string | number };

const STORAGE_KEY = 'st_household_rebate_ledger_v1';
const blank = (id: number): Entry => ({ id, store: '', item: '', shelf: '', instant: '', rebate: '', status: 'pending' });
const amount = (raw: string) => Math.max(0, Number.parseFloat(raw) || 0);
const money = (value: number) => `$${value.toFixed(2)}`;
const csvCell = (value: string | number) => `"${String(value).replace(/"/g, '""')}"`;

function loadEntries(raw: string): Entry[] {
  const parsed: unknown = JSON.parse(raw);
  if (!Array.isArray(parsed)) return [];
  return parsed.map((value: LegacyEntry, index) => {
    const status = String(value?.status ?? 'pending').toLowerCase();
    const safeStatus: Status = status === 'paid' ? 'paid' : status === 'reversed' ? 'reversed' : 'pending';
    return {
      id: Number.isFinite(Number(value?.id)) ? Number(value.id) : Date.now() + index,
      store: String(value?.store ?? ''),
      item: String(value?.item ?? ''),
      shelf: String(value?.shelf ?? ''),
      instant: String(value?.instant ?? value?.coupon ?? ''),
      rebate: String(value?.rebate ?? ''),
      status: safeStatus,
    };
  });
}

export function SavingsLedgerTool() {
  const [entries, setEntries] = useState<Entry[]>([]);
  const [ready, setReady] = useState(false);
  const [notice, setNotice] = useState('');

  useEffect(() => {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved) setEntries(loadEntries(saved));
    } catch {
      setNotice('Saved ledger data could not be read in this browser.');
    }
    setReady(true);
  }, []);

  useEffect(() => {
    if (!ready) return;
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(entries));
    } catch {
      setNotice('Ledger changes could not be saved in this browser.');
    }
  }, [entries, ready]);

  const totals = useMemo(() => entries.reduce((acc, row) => {
    const shelf = amount(row.shelf);
    const instant = Math.min(shelf, amount(row.instant));
    const rebate = amount(row.rebate);
    acc.shelf += shelf;
    acc.instant += instant;
    acc.register += shelf - instant;
    acc.rewards += rebate;
    if (row.status === 'pending') acc.pending += rebate;
    if (row.status === 'paid') acc.paid += rebate;
    if (row.status === 'reversed') acc.reversed += rebate;
    return acc;
  }, { shelf: 0, instant: 0, register: 0, rewards: 0, pending: 0, paid: 0, reversed: 0 }), [entries]);

  const patchText = (id: number, key: 'store' | 'item' | 'shelf' | 'instant' | 'rebate', value: string) => {
    setEntries((previous) => previous.map((row) => row.id === id ? { ...row, [key]: value } : row));
  };
  const add = () => setEntries((previous) => [...previous, blank(Date.now())]);
  const clear = () => { setEntries([]); setNotice('Ledger cleared.'); };

  const exportCsv = () => {
    const rows: Array<Array<string | number>> = [['Store', 'Item', 'Shelf Price', 'Instant Coupon', 'Register OOP', 'Rebate Amount', 'Rebate Status']];
    for (const row of entries) {
      const shelf = amount(row.shelf);
      const coupon = Math.min(shelf, amount(row.instant));
      const rebate = amount(row.rebate);
      rows.push([row.store, row.item, shelf.toFixed(2), coupon.toFixed(2), (shelf - coupon).toFixed(2), rebate.toFixed(2), row.status]);
    }
    const csv = rows.map((row) => row.map(csvCell).join(',')).join('\n');
    const url = URL.createObjectURL(new Blob([csv], { type: 'text/csv;charset=utf-8;' }));
    const link = document.createElement('a');
    link.href = url;
    link.download = 'savingstactic-rebate-ledger.csv';
    link.click();
    window.setTimeout(() => URL.revokeObjectURL(url), 0);
    setNotice('Ledger exported as CSV.');
  };

  return (
    <section className="tool-shell" aria-labelledby="ledger-title">
      <div className="tool-heading">
        <span className="kicker">LOCAL HOUSEHOLD LEDGER</span>
        <h2 id="ledger-title">Track register cash and later rewards</h2>
        <p>Instant discounts reduce what you pay at checkout. Rebates remain separate until the app or program confirms them.</p>
      </div>
      <div className="mt-5 flex flex-wrap justify-end gap-2">
        <button className="button-outline" type="button" onClick={exportCsv}>Export CSV</button>
        <button className="button-outline text-amber" type="button" onClick={clear}>Clear all</button>
      </div>
      <div className="mt-4 grid gap-3 border-y border-ink/30 bg-ledger px-4 py-4 sm:grid-cols-3 lg:grid-cols-6">
        <Summary label="Shelf subtotal" value={money(totals.shelf)} />
        <Summary label="Register cash" value={money(totals.register)} />
        <Summary label="Instant discounts" value={money(totals.instant)} />
        <Summary label="Rewards entered" value={money(totals.rewards)} />
        <Summary label="Pending / not paid" value={money(totals.pending)} />
        <Summary label="Paid · reversed" value={`${money(totals.paid)} · ${money(totals.reversed)}`} />
      </div>
      <div className="table-scroll mt-4" role="region" aria-label="Editable rebate ledger" tabIndex={0}>
        <table className="diagnostic-table min-w-[900px]">
          <thead><tr><th>Store</th><th>Item / trip</th><th>Shelf subtotal ($)</th><th>Instant discount ($)</th><th>Register cash ($)</th><th>Rebate ($)</th><th>Status</th><th>Action</th></tr></thead>
          <tbody>
            {entries.map((row) => {
              const shelf = amount(row.shelf);
              const instant = Math.min(shelf, amount(row.instant));
              return <tr key={row.id}>
                <td><input aria-label="Store" value={row.store} onChange={(event) => patchText(row.id, 'store', event.target.value)} placeholder="Store" /></td>
                <td><input aria-label="Item or trip" value={row.item} onChange={(event) => patchText(row.id, 'item', event.target.value)} placeholder="Grocery item" /></td>
                <td><input aria-label="Shelf subtotal" inputMode="decimal" type="number" min="0" step="0.01" value={row.shelf} onChange={(event) => patchText(row.id, 'shelf', event.target.value)} /></td>
                <td><input aria-label="Instant discounts" inputMode="decimal" type="number" min="0" step="0.01" value={row.instant} onChange={(event) => patchText(row.id, 'instant', event.target.value)} /></td>
                <td className="font-mono tabular-nums">{money(shelf - instant)}</td>
                <td><input aria-label="Rebate or reward" inputMode="decimal" type="number" min="0" step="0.01" value={row.rebate} onChange={(event) => patchText(row.id, 'rebate', event.target.value)} /></td>
                <td><select aria-label="Rebate status" value={row.status} onChange={(event) => setEntries((previous) => previous.map((item) => item.id === row.id ? { ...item, status: event.target.value as Status } : item))}><option value="pending">Pending</option><option value="paid">Paid</option><option value="reversed">Reversed</option></select></td>
                <td><button className="text-xs font-semibold text-amber underline" type="button" onClick={() => setEntries((previous) => previous.filter((item) => item.id !== row.id))}>Remove</button></td>
              </tr>;
            })}
          </tbody>
        </table>
      </div>
      {entries.length === 0 && <p className="mt-3 text-sm text-ink/65">No entries yet. Add a purchase line to begin.</p>}
      <div className="mt-4 flex flex-wrap gap-2"><button className="button-primary" type="button" onClick={add}>Add purchase line</button></div>
      <p className="mt-3 text-xs text-ink/65" aria-live="polite">{notice || 'Stored only in this browser. Pending rewards are not cash in hand; check each program’s terms, submission window, and return rules.'}</p>
    </section>
  );
}

function Summary({ label, value }: { label: string; value: string }) {
  return <div><p className="font-mono text-[10px] uppercase tracking-wide text-ink/60">{label}</p><p className="font-mono text-base font-bold tabular-nums">{value}</p></div>;
}
