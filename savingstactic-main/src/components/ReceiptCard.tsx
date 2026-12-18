import receipt from '@/data/home-receipt.json';

const cents = (value: number) => Math.round((value + Number.EPSILON) * 100) / 100;
const money = (value: number) => `$${value.toFixed(2)}`;

export function ReceiptCard() {
  const registerDue = cents(receipt.shelfPrice - receipt.storeCoupon);
  const netCost = cents(registerDue - receipt.rebate);
  const unitPrice = cents(netCost / receipt.quantity);
  const rows = [
    [receipt.labels.shelfPrice, money(receipt.shelfPrice)],
    [receipt.labels.storeCoupon, `−${money(receipt.storeCoupon)}`],
    [receipt.labels.registerDue, money(registerDue)],
    [receipt.labels.rebate, `−${money(receipt.rebate)}`],
    [receipt.labels.netCost, money(netCost)]
  ];

  return (
    <section aria-label="Worked savings receipt example" className="receipt-card mx-auto w-full max-w-md border border-ink/20 bg-white px-5 py-5 shadow-[0_2px_8px_rgba(28,27,24,0.06)] sm:px-6">
      <div className="receipt-edge" aria-hidden="true" />
      <div className="mb-3 flex items-center justify-between border-b border-dashed border-ink/30 pb-3 font-mono text-[10px] uppercase tracking-wide text-ink/80">
        <span>{receipt.title}</span><span>{receipt.example}</span>
      </div>
      <div className="space-y-2 font-mono text-[11px] tabular-nums sm:text-xs">
        {rows.map(([label, value], index) => (
          <div className={`receipt-row ${index === 2 ? 'border-t border-dashed border-ink/25 pt-2' : ''} ${index === 4 ? 'border-t border-ink/50 pt-2 font-bold' : ''}`} key={label}>
            <span>{label}</span><span className="receipt-leader" aria-hidden="true" /><span>{value}</span>
          </div>
        ))}
        <div className="receipt-row border-t border-dashed border-ink/25 pt-2">
          <span>{receipt.labels.unitPrice}</span><span className="receipt-leader" aria-hidden="true" /><span>{money(unitPrice)}/{receipt.unit}</span>
        </div>
      </div>
      <p className="mt-4 border-t border-dashed border-ink/25 pt-3 font-mono text-[10px] leading-relaxed text-ink/70">
        Register cash is {money(registerDue)}. The {money(receipt.rebate)} rebate is post-purchase and only lowers the net cost if it clears.
      </p>
      <div className="receipt-edge receipt-edge-bottom" aria-hidden="true" />
    </section>
  );
}
