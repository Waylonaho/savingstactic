'use client';

import { useEffect, useState } from 'react';

type Row = { id: number; item: string; store: string; price: string; quantity: string; unit: string };
const units = ['oz', 'lb', 'g', 'fl oz', 'ml', 'ct', 'sheets'];
const freshRow = (id: number): Row => ({ id, item: '', store: '', price: '', quantity: '', unit: 'oz' });

export function PriceBookTool() {
  const [rows, setRows] = useState<Row[]>([freshRow(1), freshRow(2)]);
  const [ready, setReady] = useState(false);
  useEffect(() => {
    try { const stored = localStorage.getItem('st-price-book'); if (stored) setRows(JSON.parse(stored) as Row[]); } catch { /* Keep a clean editable table if stored data is unreadable. */ }
    setReady(true);
  }, []);
  useEffect(() => { if (ready) localStorage.setItem('st-price-book', JSON.stringify(rows)); }, [rows, ready]);
  const update = (id: number, field: keyof Row, value: string) => setRows((prev) => prev.map((row) => row.id === id ? { ...row, [field]: value } : row));
  const add = () => setRows((prev) => [...prev, freshRow(Math.max(0, ...prev.map((row) => row.id)) + 1)]);
  const exportCsv = () => {
    const quote = (value: string | number) => `"${String(value).replaceAll('"', '""')}"`;
    const data = [['Item','Store','Shelf price','Package quantity','Unit price','Unit'], ...rows.map((r) => [r.item,r.store,r.price,r.quantity, unitCost(r),r.unit])];
    const blob = new Blob([data.map((line) => line.map(quote).join(',')).join('\r\n')], { type: 'text/csv;charset=utf-8' });
    const url = URL.createObjectURL(blob); const a = document.createElement('a'); a.href = url; a.download = 'savingstactic-price-book.csv'; a.click(); URL.revokeObjectURL(url);
  };
  const clear = () => setRows([freshRow(Date.now())]);
  return (
    <section className="tool-shell" aria-labelledby="price-book-title">
      <div className="tool-heading"><span className="kicker">LOCAL WORKSHEET</span><h2 id="price-book-title">Build a grocery price book</h2><p>Record comparable package sizes. Entries stay in this browser unless you export the CSV.</p></div>
      <div className="table-scroll" role="region" aria-label="Editable grocery price book" tabIndex={0}>
        <table className="diagnostic-table min-w-[700px]"><thead><tr><th>Item</th><th>Store</th><th>Shelf price ($)</th><th>Package size</th><th>Unit</th><th>Price per unit</th><th>Action</th></tr></thead>
          <tbody>{rows.map((row) => <tr key={row.id}><td><input aria-label="Item name" value={row.item} onChange={(e) => update(row.id,'item',e.target.value)} placeholder="Rolled oats" /></td><td><input aria-label="Store name" value={row.store} onChange={(e) => update(row.id,'store',e.target.value)} placeholder="Store" /></td><td><input aria-label="Shelf price" type="number" min="0" step="0.01" value={row.price} onChange={(e) => update(row.id,'price',e.target.value)} /></td><td><input aria-label="Package quantity" type="number" min="0" step="any" value={row.quantity} onChange={(e) => update(row.id,'quantity',e.target.value)} /></td><td><select aria-label="Package unit" value={row.unit} onChange={(e) => update(row.id,'unit',e.target.value)}>{units.map((unit) => <option key={unit}>{unit}</option>)}</select></td><td className="font-mono tabular-nums">{unitCost(row) ? `$${unitCost(row).toFixed(3)}/${row.unit}` : '—'}</td><td><button type="button" className="inline-flex min-h-9 items-center px-2 text-xs font-semibold text-navy underline" onClick={() => setRows((prev) => prev.filter((item) => item.id !== row.id))}>Remove</button></td></tr>)}</tbody>
        </table>
      </div>
      <div className="mt-4 flex flex-wrap gap-2"><button className="button-primary" type="button" onClick={add}>Add item</button><button className="button-outline" type="button" onClick={exportCsv}>Export CSV</button><button className="button-outline" type="button" onClick={clear}>Clear list</button></div>
      <p className="mt-3 text-xs text-ink/65">Compare like units and package contents. A shelf-price benchmark is not a promise that a sale or rebate will be available.</p>
    </section>
  );
}

function unitCost(row: Row) { const price = Number(row.price); const quantity = Number(row.quantity); return Number.isFinite(price) && Number.isFinite(quantity) && quantity > 0 ? price / quantity : 0; }
