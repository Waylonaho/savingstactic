'use client';

import { useMemo, useState } from 'react';

const moneyPerUnit = (value: number) => `$${value.toFixed(3)}`;

export function ShrinkflationCalculator() {
  const [oldSize, setOldSize] = useState(18);
  const [oldPrice, setOldPrice] = useState(4);
  const [newSize, setNewSize] = useState(15.3);
  const [newPrice, setNewPrice] = useState(4);
  const result = useMemo(() => {
    const oldUnit = oldSize > 0 ? oldPrice / oldSize : 0;
    const newUnit = newSize > 0 ? newPrice / newSize : 0;
    const change = oldUnit > 0 ? ((newUnit - oldUnit) / oldUnit) * 100 : 0;
    const sizeChange = oldSize > 0 ? ((newSize - oldSize) / oldSize) * 100 : 0;
    return { oldUnit, newUnit, change, sizeChange };
  }, [oldSize, oldPrice, newSize, newPrice]);
  const field = (label: string, value: number, set: (value: number) => void, step: string) => (
    <label className="field-label">{label}<input type="number" min="0" step={step} value={value} onChange={(event) => set(Math.max(0, Number(event.target.value) || 0))} /></label>
  );

  return (
    <section className="tool-shell" aria-labelledby="shrinkflation-title">
      <div className="tool-heading"><span className="kicker">UNIT-COST CHECK</span><h2 id="shrinkflation-title">Measure the change per unit</h2><p>Enter the old and current package size and price in matching units. The percentage compares unit prices, not package sizes.</p></div>
      <div className="grid gap-4 sm:grid-cols-2">
        <fieldset className="calc-panel"><legend className="font-heading text-base font-bold">Previous package</legend><div className="grid gap-3">{field('Old size (oz, count, or other unit)', oldSize, setOldSize, 'any')}{field('Old price ($)', oldPrice, setOldPrice, '0.01')}</div></fieldset>
        <fieldset className="calc-panel"><legend className="font-heading text-base font-bold">Current package</legend><div className="grid gap-3">{field('New size (same unit as before)', newSize, setNewSize, 'any')}{field('New price ($)', newPrice, setNewPrice, '0.01')}</div></fieldset>
      </div>
      <div className="mt-5 grid gap-3 border-y border-ink/30 bg-ledger px-4 py-4 sm:grid-cols-2 lg:grid-cols-4" aria-live="polite">
        <Result label="Old unit price" value={`${moneyPerUnit(result.oldUnit)} / unit`} />
        <Result label="New unit price" value={`${moneyPerUnit(result.newUnit)} / unit`} />
        <Result label="Unit-price change" value={`${result.change >= 0 ? '+' : ''}${result.change.toFixed(1)}%`} />
        <Result label="Package-size change" value={`${result.sizeChange >= 0 ? '+' : ''}${result.sizeChange.toFixed(1)}%`} />
      </div>
      <p className="mt-3 text-xs text-ink/65">With 18 oz reduced to 15.3 oz at the same $4.00 price, package size falls 15.0% while unit cost rises about 17.6%. Results use the values entered and do not account for coupons or tax.</p>
    </section>
  );
}

function Result({ label, value }: { label: string; value: string }) {
  return <div><p className="font-mono text-[10px] uppercase tracking-wide text-ink/60">{label}</p><p className="font-mono text-base font-bold tabular-nums">{value}</p></div>;
}
