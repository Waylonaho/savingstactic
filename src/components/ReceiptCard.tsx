import receipt from '@/data/home-receipt.json';

const cents = (value: number) => Math.round((value + Number.EPSILON) * 100) / 100;
const money = (value: number) => `$${value.toFixed(2)}`;

export function ReceiptCard() {
  const registerDue = cents(receipt.shelfPrice - receipt.storeCoupon);
  const netCost = cents(registerDue - receipt.rebate);
  const unitPrice = cents(netCost / receipt.quantity);

  const rows = [
    { label: receipt.labels.shelfPrice, value: money(receipt.shelfPrice), style: '' },
    { label: receipt.labels.storeCoupon, value: `−${money(receipt.storeCoupon)}`, style: 'text-forest' },
    { label: receipt.labels.registerDue, value: money(registerDue), style: 'border-t border-rule pt-2.5 font-bold' },
    { label: receipt.labels.rebate, value: `−${money(receipt.rebate)}`, style: 'text-forest' },
    { label: receipt.labels.netCost, value: money(netCost), style: 'border-t border-ink pt-2.5 font-bold text-ink' }
  ];

  return (
    <section
      aria-label="Worked savings receipt example"
      className="mx-auto w-full max-w-md border border-ink bg-white"
    >
      <div className="flex items-center justify-between border-b border-rule bg-ledger px-5 py-3 font-mono text-[10px] font-bold uppercase tracking-[0.08em] text-muted">
        <span>{receipt.title}</span>
        <span>{receipt.example}</span>
      </div>

      <div className="px-5 py-5">
        <div className="space-y-2.5 font-mono text-xs tabular-nums">
          {rows.map((row) => (
            <div
              key={row.label}
              className={`flex items-baseline justify-between gap-4 ${row.style}`}
            >
              <span>{row.label}</span>
              <span>{row.value}</span>
            </div>
          ))}

          <div className="flex items-baseline justify-between gap-4 border-t border-dashed border-rule pt-2.5 font-bold text-forest">
            <span>{receipt.labels.unitPrice}</span>
            <span>
              {money(unitPrice)}/{receipt.unit}
            </span>
          </div>
        </div>

        <p className="mt-4 border-t border-rule pt-3 text-xs leading-relaxed text-muted">
          Register cash due is <strong className="font-mono text-ink">{money(registerDue)}</strong>. The{' '}
          <strong className="font-mono text-ink">{money(receipt.rebate)}</strong> rebate only lowers your net cost after it clears.
        </p>
      </div>
    </section>
  );
}
