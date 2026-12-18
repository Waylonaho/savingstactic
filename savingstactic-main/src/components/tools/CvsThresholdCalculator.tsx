'use client';

import { useMemo, useState, type ChangeEvent } from 'react';

const fmt = (n: number) => `$${n.toFixed(2)}`;
const round = (n: number) => Math.round((n + Number.EPSILON) * 100) / 100;

export function CvsThresholdCalculator() {
  const [goal, setGoal] = useState(30);
  const [rate, setRate] = useState<98 | 100>(98);
  const [qualifyingSpend, setQualifyingSpend] = useState(30);
  const [storeCoupons, setStoreCoupons] = useState(0);
  const [manufacturerCoupons, setManufacturerCoupons] = useState(0);
  const [extraBucksUsed, setExtraBucksUsed] = useState(0);
  const [extraBucksEarned, setExtraBucksEarned] = useState(10);
  const math = useMemo(() => {
    const threshold = round(goal * rate / 100);
    const qualifies = qualifyingSpend + 0.00001 >= threshold;
    const due = Math.max(0, qualifyingSpend - storeCoupons - manufacturerCoupons - extraBucksUsed);
    const reward = qualifies ? extraBucksEarned : 0;
    return { threshold, qualifies, due, reward, net: Math.max(0, due - reward) };
  }, [goal, rate, qualifyingSpend, storeCoupons, manufacturerCoupons, extraBucksUsed, extraBucksEarned]);
  const targets = [10, 12, 15, 20, 25, 30, 40];
  const setNumber = (setter: (value: number) => void) => (event: ChangeEvent<HTMLInputElement>) => setter(Math.max(0, Number(event.target.value) || 0));

  return (
    <section className="tool-shell" aria-labelledby="cvs-threshold-title">
      <div className="tool-heading"><span className="kicker">CVS EXTRA CARE</span><h2 id="cvs-threshold-title">Spend-threshold check</h2><p>Enter the qualifying subtotal shown by your specific offer or receipt. The calculator does not guess which coupons count; the 98% setting is an estimate, not a guaranteed corporate rule.</p></div>
      <div className="grid gap-4 sm:grid-cols-2">
        <label className="field-label">Advertised spend goal ($)<input type="number" min="0" step="0.01" value={goal} onChange={setNumber(setGoal)} /></label>
        <label className="field-label">Threshold scenario<select value={rate} onChange={(event) => setRate(Number(event.target.value) as 98 | 100)}><option value="98">98% estimate</option><option value="100">100% strict target</option></select></label>
        <label className="field-label">Qualifying subtotal from offer / receipt ($)<input type="number" min="0" step="0.01" value={qualifyingSpend} onChange={setNumber(setQualifyingSpend)} /></label>
        <label className="field-label">Store coupons reducing checkout amount ($)<input type="number" min="0" step="0.01" value={storeCoupons} onChange={setNumber(setStoreCoupons)} /></label>
        <label className="field-label">Manufacturer coupons reducing checkout amount ($)<input type="number" min="0" step="0.01" value={manufacturerCoupons} onChange={setNumber(setManufacturerCoupons)} /></label>
        <label className="field-label">ExtraBucks used as tender ($)<input type="number" min="0" step="0.01" value={extraBucksUsed} onChange={setNumber(setExtraBucksUsed)} /></label>
        <label className="field-label">ExtraBucks advertised if qualified ($)<input type="number" min="0" step="0.01" value={extraBucksEarned} onChange={setNumber(setExtraBucksEarned)} /></label>
      </div>
      <div className="mt-5 grid gap-3 border-y border-ink/30 bg-ledger px-4 py-4 sm:grid-cols-2 lg:grid-cols-3" aria-live="polite">
        <Result label="Threshold scenario" value={fmt(math.threshold)} />
        <Result label="Status from entered qualifying subtotal" value={math.qualifies ? 'Modeled as met' : 'Not met'} />
        <Result label="Estimated register cash before tax" value={fmt(math.due)} />
        <Result label="Reward modeled if issued" value={fmt(math.reward)} />
        <Result label="Estimated later cost if issued" value={fmt(math.net)} />
      </div>
      <div className="mt-5"><h3 className="font-heading text-base font-bold">Quick 98% reference</h3><p className="mt-1 text-xs text-ink/65">For comparison only: this is arithmetic on the advertised threshold, not a promise that a specific CVS offer will trigger at that amount.</p><div className="table-scroll mt-2" role="region" aria-label="CVS threshold reference table" tabIndex={0}><table className="diagnostic-table min-w-[440px]"><thead><tr><th>Advertised spend</th><th>98% arithmetic estimate</th><th>Difference from goal</th></tr></thead><tbody>{targets.map((amount) => <tr key={amount}><td>{fmt(amount)}</td><td>{fmt(round(amount * 0.98))}</td><td>{fmt(round(amount * 0.02))}</td></tr>)}</tbody></table></div></div>
      <p className="mt-3 text-xs text-ink/65">Confirm eligible items, coupon treatment, exclusions, taxes, and return rules in the exact offer. Register cash is immediate; a reward is separate and may be issued or reversed under program terms.</p>
    </section>
  );
}

function Result({ label, value }: { label: string; value: string }) {
  return <div><p className="font-mono text-[10px] uppercase tracking-wide text-ink/60">{label}</p><p className="font-mono text-base font-bold tabular-nums">{value}</p></div>;
}
