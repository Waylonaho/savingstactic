'use client';

import { useMemo, useState } from 'react';

const moneyPerUnit = (value: number) => `$${value.toFixed(3)}`;
const dollars = (value: number) => `$${value.toFixed(2)}`;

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
    const equivalentOldPrice = oldSize > 0 && newSize > 0 ? newUnit * oldSize : 0;
    return { oldUnit, newUnit, change, sizeChange, equivalentOldPrice };
  }, [oldSize, oldPrice, newSize, newPrice]);

  const resetExample = () => {
    setOldSize(18);
    setOldPrice(4);
    setNewSize(15.3);
    setNewPrice(4);
  };

  const field = (label: string, value: number, set: (value: number) => void, step: string) => (
    <label className="field-label">
      {label}
      <input
        type="number"
        inputMode="decimal"
        min="0"
        step={step}
        value={value}
        onChange={(event) => set(Math.max(0, Number(event.target.value) || 0))}
      />
    </label>
  );

  const hasValidInputs = oldSize > 0 && newSize > 0 && oldPrice > 0;

  return (
    <section className="tool-shell" aria-labelledby="shrinkflation-title">
      <div className="tool-heading">
        <span className="kicker">UNIT-COST CHECK</span>
        <div className="flex flex-wrap items-baseline justify-between gap-2">
          <h2 id="shrinkflation-title">Measure the change per unit</h2>
          <button
            type="button"
            onClick={resetExample}
            className="text-xs font-semibold text-navy underline underline-offset-2"
          >
            Reset example
          </button>
        </div>
        <p>
          Enter the old and current package size and price in matching units (both in oz, both in count, etc.). The unit-price change shows the true cost increase even when the shelf price stays the same.
        </p>
      </div>

      <div className="grid gap-4 sm:grid-cols-2">
        <fieldset className="calc-panel">
          <legend className="font-heading text-base font-bold">Previous package</legend>
          <div className="grid gap-3">
            {field('Old size (oz, count, or other unit)', oldSize, setOldSize, 'any')}
            {field('Old price ($)', oldPrice, setOldPrice, '0.01')}
          </div>
        </fieldset>
        <fieldset className="calc-panel">
          <legend className="font-heading text-base font-bold">Current package</legend>
          <div className="grid gap-3">
            {field('New size (same unit as before)', newSize, setNewSize, 'any')}
            {field('New price ($)', newPrice, setNewPrice, '0.01')}
          </div>
        </fieldset>
      </div>

      <div
        className="mt-5 grid gap-3 border-y border-ink/30 bg-ledger px-4 py-4 sm:grid-cols-2 lg:grid-cols-5"
        aria-live="polite"
      >
        <Result label="Old unit price" value={`${moneyPerUnit(result.oldUnit)} / unit`} />
        <Result label="New unit price" value={`${moneyPerUnit(result.newUnit)} / unit`} />
        <Result
          label="Unit-price change"
          value={`${result.change >= 0 ? '+' : ''}${result.change.toFixed(1)}%`}
        />
        <Result
          label="Package-size change"
          value={`${result.sizeChange >= 0 ? '+' : ''}${result.sizeChange.toFixed(1)}%`}
        />
        <Result
          label={`Old size at new rate`}
          value={hasValidInputs ? dollars(result.equivalentOldPrice) : '—'}
        />
      </div>

      <p className="mt-3 text-xs leading-relaxed text-ink/70">
        {hasValidInputs ? (
          <>
            At the current rate, buying the original <strong>{oldSize}</strong>-unit size would cost{' '}
            <strong>{dollars(result.equivalentOldPrice)}</strong> instead of {dollars(oldPrice)}. Results do not include coupons or sales tax.
          </>
        ) : (
          'Enter sizes and an old price greater than zero to calculate the real unit-cost change.'
        )}
      </p>
    </section>
  );
}

function Result({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <p className="font-mono text-[10px] uppercase tracking-wide text-ink/60">{label}</p>
      <p className="font-mono text-base font-bold tabular-nums">{value}</p>
    </div>
  );
}
