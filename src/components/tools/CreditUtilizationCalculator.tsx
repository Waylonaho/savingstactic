'use client';

import { useMemo, useState, type ChangeEvent } from 'react';

const money = (amount: number) => `$${Math.ceil(amount).toLocaleString()}`;

export function CreditUtilizationCalculator() {
  const [limit, setLimit] = useState(1500);
  const [balance, setBalance] = useState(620);

  const values = useMemo(() => {
    const utilization = limit > 0 ? (balance / limit) * 100 : 0;
    const band = utilization > 30 ? 'High (>30%)' : utilization > 9 ? 'Moderate (10%–30%)' : 'Low (≤9%)';
    return {
      utilization,
      band,
      under30: Math.max(0, balance - limit * 0.30),
      under9: Math.max(0, balance - limit * 0.09)
    };
  }, [limit, balance]);

  const setValue = (setter: (next: number) => void) => (event: ChangeEvent<HTMLInputElement>) =>
    setter(Math.max(0, Number(event.target.value) || 0));

  return (
    <section id="utilization-calc" className="tool-shell scroll-mt-24" aria-labelledby="utilization-title">
      <div className="tool-heading">
        <span className="kicker">BROWSER CALCULATOR</span>
        <h2 id="utilization-title">Credit utilization and paydown estimate</h2>
        <p>Compare a reported statement balance with your total card limits. Lower utilization can matter to credit scoring, but this calculator does not predict score changes.</p>
      </div>
      <div className="grid gap-4 sm:grid-cols-2">
        <label className="field-label">
          Total credit limits across cards ($)
          <input
            type="number"
            inputMode="decimal"
            min="1"
            step="50"
            value={limit}
            onChange={setValue((next) => setLimit(Math.max(1, next)))}
          />
        </label>
        <label className="field-label">
          Current reported statement balance ($)
          <input
            type="number"
            inputMode="decimal"
            min="0"
            step="10"
            value={balance}
            onChange={setValue(setBalance)}
          />
        </label>
      </div>
      <div className="mt-5 grid gap-3 border-y border-ink/30 bg-ledger px-4 py-4 sm:grid-cols-2 lg:grid-cols-4" aria-live="polite">
        <Result label="Current utilization" value={`${values.utilization.toFixed(1)}%`} />
        <Result label="Utilization band" value={values.band} />
        <Result label="Paydown to 30% or less" value={values.under30 === 0 ? 'Already at target' : money(values.under30)} />
        <Result label="Paydown to 9% or less" value={values.under9 === 0 ? 'Already at target' : money(values.under9)} />
      </div>
      <p className="mt-3 text-xs leading-relaxed text-ink/70">
        Targets are arithmetic illustrations, not scoring guarantees or individualized financial advice. Issuers may report balances on different dates; check your account and statements. If you are building credit without a security deposit,{' '}
        <a href="https://www.cred.ai" target="_blank" rel="noopener noreferrer" className="font-semibold text-navy underline underline-offset-2">
          cred.ai
        </a>{' '}
        is one debit-linked option (enter <strong className="font-mono text-ink">RZLGDB</strong> in the &ldquo;Special Code&rdquo; field after your email).
      </p>
    </section>
  );
}

function Result({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <p className="font-mono text-[10px] uppercase tracking-wide text-ink/60">{label}</p>
      <p className="font-mono text-lg font-bold tabular-nums">{value}</p>
    </div>
  );
}
