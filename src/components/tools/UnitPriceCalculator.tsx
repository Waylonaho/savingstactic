'use client';

import { useEffect, useMemo, useState } from 'react';

type Mode = 'weight' | 'volume' | 'count' | 'paper';
type Unit = { value: string; label: string; factor: number; needsExtra?: boolean; extraLabel?: string };
type ModeConfig = { baseLabel: string; unitLabel: string; defaultA: string; defaultB: string; units: Unit[] };
type Option = { price: string; size: string; unit: string; coupon: string; rebate: string; extra: string };
type SavedPrice = { id: string; name: string; unitPrice: string; checkoutTotal: string; date: string };
type OptionResult = {
  valid: boolean;
  price: number;
  baseUnits: number;
  coupon: number;
  rebate: number;
  checkoutTotal: number;
  shelfUnit: number;
  checkoutUnit: number;
  rebateUnit: number;
};

const STORAGE_KEY = 'savingstactic_price_book_v1';
const PREVIOUS_MIGRATION_KEY = 'st-price-targets';
const MODE_CONFIG: Record<Mode, ModeConfig> = {
  weight: {
    baseLabel: 'Base: oz',
    unitLabel: 'oz',
    defaultA: 'oz',
    defaultB: 'lb',
    units: [
      { value: 'oz', label: 'Ounces (oz)', factor: 1 },
      { value: 'lb', label: 'Pounds (lb = 16 oz)', factor: 16 },
      { value: 'g', label: 'Grams (g = 0.035274 oz)', factor: 0.0352739619 },
    ],
  },
  volume: {
    baseLabel: 'Base: fl oz',
    unitLabel: 'fl oz',
    defaultA: 'floz',
    defaultB: 'floz',
    units: [
      { value: 'floz', label: 'Fluid ounces (fl oz)', factor: 1 },
      { value: 'qt', label: 'Quarts (qt = 32 fl oz)', factor: 32 },
      { value: 'gal', label: 'Gallons (gal = 128 fl oz)', factor: 128 },
      { value: 'ml', label: 'Milliliters (ml = 0.033814 fl oz)', factor: 0.0338140227 },
    ],
  },
  count: {
    baseLabel: 'Base: load/count',
    unitLabel: 'load/count',
    defaultA: 'ct',
    defaultB: 'ct',
    units: [{ value: 'ct', label: 'Loads / count (ct)', factor: 1 }],
  },
  paper: {
    baseLabel: 'Base: 100 sheets',
    unitLabel: '100 sheets',
    defaultA: 'rolls',
    defaultB: 'sheets100',
    units: [
      { value: 'sheets100', label: 'Total sheets (per 100)', factor: 0.01 },
      { value: 'rolls', label: 'Rolls × sheets per roll', factor: 1, needsExtra: true, extraLabel: 'Sheets per roll' },
    ],
  },
};

const initialA: Option = { price: '1.99', size: '16', unit: 'oz', coupon: '0.00', rebate: '0.00', extra: '250' };
const initialB: Option = { price: '3.48', size: '2', unit: 'lb', coupon: '0.00', rebate: '0.00', extra: '250' };
const amount = (raw: string) => Math.max(0, Number.parseFloat(raw) || 0);
const dollars = (value: number, places = 2) => `$${value.toFixed(places)}`;
const isMode = (value: string | null): value is Mode => value !== null && value in MODE_CONFIG;

function defaultOption(mode: Mode, side: 'a' | 'b'): Option {
  const unit = side === 'a' ? MODE_CONFIG[mode].defaultA : MODE_CONFIG[mode].defaultB;
  if (mode === 'paper') {
    return side === 'a'
      ? { price: '14.99', size: '12', unit, coupon: '0.00', rebate: '0.00', extra: '250' }
      : { price: '19.99', size: '4000', unit, coupon: '0.00', rebate: '0.00', extra: '250' };
  }
  return { price: '0.00', size: '1', unit, coupon: '0.00', rebate: '0.00', extra: '250' };
}

function getUnit(mode: Mode, value: string): Unit {
  return MODE_CONFIG[mode].units.find((unit) => unit.value === value) ?? MODE_CONFIG[mode].units[0];
}

function computeOption(option: Option, mode: Mode): OptionResult {
  const price = amount(option.price);
  const size = amount(option.size);
  const unit = getUnit(mode, option.unit);
  const baseUnits = unit.needsExtra ? size * (amount(option.extra) / 100) : size * unit.factor;
  const coupon = amount(option.coupon);
  const rebate = amount(option.rebate);
  const checkoutTotal = Math.max(0, price - coupon);
  const netAfterRebate = Math.max(0, checkoutTotal - rebate);
  const valid = baseUnits > 0;
  return {
    valid,
    price,
    baseUnits,
    coupon,
    rebate,
    checkoutTotal,
    shelfUnit: valid ? price / baseUnits : 0,
    checkoutUnit: valid ? checkoutTotal / baseUnits : 0,
    rebateUnit: valid ? netAfterRebate / baseUnits : 0,
  };
}

function parseSavedRows(raw: string): SavedPrice[] {
  const parsed: unknown = JSON.parse(raw);
  if (!Array.isArray(parsed)) return [];
  return parsed.flatMap((item: unknown, index: number) => {
    if (!item || typeof item !== 'object') return [];
    const row = item as Record<string, unknown>;
    const legacyCost = Number(row.cost);
    return [{
      id: String(row.id ?? `migrated-${index}-${Date.now()}`),
      name: String(row.name ?? 'Saved target'),
      unitPrice: String(row.unitPrice ?? (Number.isFinite(legacyCost) ? `${dollars(legacyCost, 3)} / ${String(row.unit ?? '')}` : '—')),
      checkoutTotal: String(row.checkoutTotal ?? '—'),
      date: String(row.date ?? ''),
    }];
  });
}

function csvCell(value: string): string {
  return `"${value.replace(/"/g, '""')}"`;
}

function CostPanel({ side, value, mode, result, onChange }: {
  side: 'a' | 'b';
  value: Option;
  mode: Mode;
  result: OptionResult;
  onChange: (next: Option) => void;
}) {
  const label = side.toUpperCase();
  const config = MODE_CONFIG[mode];
  const selectedUnit = getUnit(mode, value.unit);
  const patch = (key: keyof Option, nextValue: string) => onChange({ ...value, [key]: nextValue });
  return (
    <fieldset className="border border-rule bg-white p-4 sm:p-5">
      <legend className="px-1 font-heading text-base font-bold text-navy">Option {label}</legend>
      <p className="mb-4 font-mono text-xs text-ink/60">{config.baseLabel}</p>
      <div className="grid grid-cols-2 gap-3">
        <label className="field-label">Shelf price ($)
          <input aria-label={`Option ${label} shelf price`} inputMode="decimal" type="number" min="0" step="0.01" value={value.price} onChange={(event) => patch('price', event.target.value)} />
        </label>
        <label className="field-label">Package size
          <input aria-label={`Option ${label} package size`} inputMode="decimal" type="number" min="0" step="any" value={value.size} onChange={(event) => patch('size', event.target.value)} />
        </label>
      </div>
      <label className="field-label mt-3">Unit
        <select aria-label={`Option ${label} unit`} value={value.unit} onChange={(event) => patch('unit', event.target.value)}>
          {config.units.map((unit) => <option key={unit.value} value={unit.value}>{unit.label}</option>)}
        </select>
      </label>
      {selectedUnit.needsExtra && <label className="field-label mt-3">{selectedUnit.extraLabel ?? 'Multiplier'}
        <input aria-label={`Option ${label} ${selectedUnit.extraLabel ?? 'multiplier'}`} inputMode="decimal" type="number" min="0" step="any" value={value.extra} onChange={(event) => patch('extra', event.target.value)} />
      </label>}
      <div className="mt-3 grid grid-cols-2 gap-3">
        <label className="field-label">Store coupon ($)
          <input aria-label={`Option ${label} store coupon`} inputMode="decimal" type="number" min="0" step="0.01" value={value.coupon} onChange={(event) => patch('coupon', event.target.value)} />
        </label>
        <label className="field-label">App rebate ($)
          <input aria-label={`Option ${label} app rebate`} inputMode="decimal" type="number" min="0" step="0.01" value={value.rebate} onChange={(event) => patch('rebate', event.target.value)} />
        </label>
      </div>
      <dl className="mt-4 space-y-1 border-t border-rule pt-3 font-mono text-xs tabular-nums">
        <div className="flex flex-wrap justify-between gap-x-3"><dt>Shelf unit price</dt><dd>{dollars(result.shelfUnit, 3)} / {config.unitLabel}</dd></div>
        <div className="flex flex-wrap justify-between gap-x-3 font-bold text-navy"><dt>Checkout unit price</dt><dd>{dollars(result.checkoutUnit, 3)} / {config.unitLabel}</dd></div>
        <div className="flex flex-wrap justify-between gap-x-3 text-amber"><dt>After rebate, if cleared</dt><dd>{dollars(result.rebateUnit, 3)} / {config.unitLabel}</dd></div>
      </dl>
      {!result.valid && <p className="mt-2 text-xs text-amber" role="status">Enter a package size greater than zero.</p>}
    </fieldset>
  );
}

export function UnitPriceCalculator() {
  const [mode, setMode] = useState<Mode>('weight');
  const [itemName, setItemName] = useState('');
  const [a, setA] = useState<Option>(initialA);
  const [b, setB] = useState<Option>(initialB);
  const [savedRows, setSavedRows] = useState<SavedPrice[]>([]);
  const [storageReady, setStorageReady] = useState(false);
  const [feedback, setFeedback] = useState('');
  const [shareFallback, setShareFallback] = useState('');
  const config = MODE_CONFIG[mode];
  const resultA = useMemo(() => computeOption(a, mode), [a, mode]);
  const resultB = useMemo(() => computeOption(b, mode), [b, mode]);

  const comparison = useMemo(() => {
    if (!resultA.valid && !resultB.valid) return null;
    const isTie = resultA.valid && resultB.valid && Math.abs(resultA.checkoutUnit - resultB.checkoutUnit) < 0.0005;
    const winner = !resultA.valid ? 'B' : !resultB.valid ? 'A' : resultA.checkoutUnit <= resultB.checkoutUnit ? 'A' : 'B';
    const winningResult = winner === 'A' ? resultA : resultB;
    const otherResult = winner === 'A' ? resultB : resultA;
    const otherLabel = winner === 'A' ? 'Option B' : 'Option A';
    return {
      isTie,
      winner,
      winningResult,
      otherResult,
      otherLabel,
      name: itemName.trim() || `Option ${winner} (${mode})`,
      difference: resultA.valid && resultB.valid ? Math.abs(resultA.checkoutUnit - resultB.checkoutUnit) : 0,
    };
  }, [itemName, mode, resultA, resultB]);

  useEffect(() => {
    try {
      const stored = localStorage.getItem(STORAGE_KEY);
      const previous = stored === null ? localStorage.getItem(PREVIOUS_MIGRATION_KEY) : null;
      const rows = stored !== null ? parseSavedRows(stored) : previous !== null ? parseSavedRows(previous) : [];
      setSavedRows(rows);
      setStorageReady(true);
    } catch {
      setFeedback('This browser could not read saved price targets.');
      setStorageReady(true);
    }
  }, []);

  useEffect(() => {
    if (!storageReady) return;
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(savedRows));
    } catch {
      setFeedback('Price-book changes could not be saved in this browser.');
    }
  }, [savedRows, storageReady]);

  useEffect(() => {
    const query = new URLSearchParams(window.location.search);
    if (![...query.keys()].length) return;
    const queryMode = isMode(query.get('mode')) ? query.get('mode') as Mode : 'weight';
    const baseA = defaultOption(queryMode, 'a');
    const baseB = defaultOption(queryMode, 'b');
    const validUnit = (side: 'a' | 'b', fallback: string) => {
      const candidate = query.get(`${side}u`);
      return candidate && MODE_CONFIG[queryMode].units.some((unit) => unit.value === candidate) ? candidate : fallback;
    };
    setMode(queryMode);
    setItemName(query.get('item') ?? '');
    setA({
      ...baseA,
      price: query.get('ap') ?? baseA.price,
      size: query.get('as') ?? baseA.size,
      unit: validUnit('a', baseA.unit),
      coupon: query.get('ac') ?? baseA.coupon,
      rebate: query.get('ar') ?? baseA.rebate,
      extra: query.get('ax') ?? baseA.extra,
    });
    setB({
      ...baseB,
      price: query.get('bp') ?? baseB.price,
      size: query.get('bs') ?? baseB.size,
      unit: validUnit('b', baseB.unit),
      coupon: query.get('bc') ?? baseB.coupon,
      rebate: query.get('br') ?? baseB.rebate,
      extra: query.get('bx') ?? baseB.extra,
    });
  }, []);

  const changeMode = (nextMode: Mode) => {
    setMode(nextMode);
    setA((current) => ({ ...current, unit: MODE_CONFIG[nextMode].defaultA, ...(nextMode === 'paper' ? { price: '14.99', size: '12', extra: '250' } : {}) }));
    setB((current) => ({ ...current, unit: MODE_CONFIG[nextMode].defaultB, ...(nextMode === 'paper' ? { price: '19.99', size: '4000' } : {}) }));
    setFeedback('');
    setShareFallback('');
  };

  const applyPreset = (preset: 'pasta' | 'oil' | 'detergent' | 'paper') => {
    const presets: Record<typeof preset, { mode: Mode; name: string; a: Option; b: Option }> = {
      pasta: {
        mode: 'weight', name: 'Pantry Pasta',
        a: { price: '1.99', size: '16', unit: 'oz', coupon: '0.00', rebate: '0.00', extra: '250' },
        b: { price: '3.48', size: '2', unit: 'lb', coupon: '0.00', rebate: '0.00', extra: '250' },
      },
      oil: {
        mode: 'volume', name: 'Cooking Oil',
        a: { price: '8.99', size: '16.9', unit: 'floz', coupon: '1.00', rebate: '0.00', extra: '250' },
        b: { price: '15.49', size: '33.8', unit: 'floz', coupon: '0.00', rebate: '2.00', extra: '250' },
      },
      detergent: {
        mode: 'count', name: 'Laundry Detergent',
        a: { price: '11.99', size: '64', unit: 'ct', coupon: '2.00', rebate: '0.00', extra: '250' },
        b: { price: '18.99', size: '120', unit: 'ct', coupon: '0.00', rebate: '3.00', extra: '250' },
      },
      paper: {
        mode: 'paper', name: 'Bath Tissue',
        a: { price: '14.99', size: '12', unit: 'rolls', coupon: '0.00', rebate: '0.00', extra: '250' },
        b: { price: '19.99', size: '4000', unit: 'sheets100', coupon: '0.00', rebate: '0.00', extra: '250' },
      },
    };
    const selected = presets[preset];
    setMode(selected.mode);
    setItemName(selected.name);
    setA(selected.a);
    setB(selected.b);
    setFeedback('');
    setShareFallback('');
  };

  const resetInputs = () => {
    setItemName('');
    setA((current) => ({ ...current, price: '0.00', size: '1', coupon: '0.00', rebate: '0.00' }));
    setB((current) => ({ ...current, price: '0.00', size: '1', coupon: '0.00', rebate: '0.00' }));
    setFeedback('Inputs reset. Saved price targets were kept.');
    setShareFallback('');
  };

  useEffect(() => {
    if ('serviceWorker' in navigator) void navigator.serviceWorker.register('/sw.js').catch(() => {});
  }, []);

  const saveWinner = () => {
    if (!comparison) return;
    const winner = comparison.winningResult;
    const newRow: SavedPrice = {
      id: `${Date.now()}-${savedRows.length}`,
      name: comparison.name,
      unitPrice: `${dollars(winner.checkoutUnit, 3)} / ${config.unitLabel}`,
      checkoutTotal: dollars(winner.checkoutTotal),
      date: new Date().toLocaleDateString(),
    };
    setSavedRows((current) => [newRow, ...current]);
    setFeedback('Lowest checkout unit price saved in this browser.');
    setShareFallback('');
  };

  const shareMath = async () => {
    const query = new URLSearchParams({
      mode,
      item: itemName.trim(),
      ap: a.price,
      as: a.size,
      au: a.unit,
      ac: a.coupon,
      ar: a.rebate,
      ax: a.extra,
      bp: b.price,
      bs: b.size,
      bu: b.unit,
      bc: b.coupon,
      br: b.rebate,
      bx: b.extra,
    });
    const shareUrl = `${window.location.origin}${window.location.pathname}?${query.toString()}`;
    try {
      if (!navigator.clipboard?.writeText) throw new Error('Clipboard unavailable');
      await navigator.clipboard.writeText(shareUrl);
      setFeedback('Link copied.');
      setShareFallback('');
    } catch {
      setFeedback('Copy this link to share the calculation:');
      setShareFallback(shareUrl);
    }
  };

  const exportPriceBook = () => {
    const rows = [['Item', 'Unit Price', 'Checkout Total', 'Date'], ...savedRows.map((row) => [row.name, row.unitPrice, row.checkoutTotal, row.date])];
    const csv = rows.map((row) => row.map(csvCell).join(',')).join('\n');
    const url = URL.createObjectURL(new Blob([csv], { type: 'text/csv;charset=utf-8;' }));
    const link = document.createElement('a');
    link.href = url;
    link.download = 'savingstactic-price-book.csv';
    link.click();
    window.setTimeout(() => URL.revokeObjectURL(url), 0);
    setFeedback('Price book exported as CSV.');
  };

  return (
    <section className="tool-shell" aria-labelledby="unit-price-tool-title">
      <div className="tool-heading">
        <span className="kicker">DEAL MATH TOOL</span>
        <h2 id="unit-price-tool-title">Compare two package sizes</h2>
        <p>Compare ounces, pounds, grams, liquid volume, loads, count, or paper by the same base unit. Checkout unit price reflects instant store coupons; rebate value is shown separately for when it clears.</p>
      </div>

      <fieldset className="mt-5">
        <legend className="mb-2 text-xs font-bold uppercase tracking-wide text-ink/65">Measurement category</legend>
        <div className="grid grid-cols-2 gap-2 sm:grid-cols-4">
          {([
            ['weight', 'Weight (oz, lb, g)'],
            ['volume', 'Liquid (fl oz, qt, gal, ml)'],
            ['count', 'Loads / count'],
            ['paper', 'Paper (per 100 sheets)'],
          ] as const).map(([value, label]) => (
            <button key={value} type="button" aria-pressed={mode === value} className={mode === value ? 'button-primary text-left' : 'button-outline text-left'} onClick={() => changeMode(value)}>{label}</button>
          ))}
        </div>
      </fieldset>

      <div className="mt-4 flex flex-wrap items-center gap-x-3 gap-y-2 text-xs">
        <span className="font-bold text-ink">Quick examples:</span>
        <button type="button" className="text-navy underline" onClick={() => applyPreset('pasta')}>Pasta (16 oz vs 2 lb)</button>
        <span aria-hidden="true">·</span>
        <button type="button" className="text-navy underline" onClick={() => applyPreset('oil')}>Olive oil (16.9 vs 33.8 fl oz)</button>
        <span aria-hidden="true">·</span>
        <button type="button" className="text-navy underline" onClick={() => applyPreset('detergent')}>Detergent (64 vs 120 loads)</button>
        <span aria-hidden="true">·</span>
        <button type="button" className="text-navy underline" onClick={() => applyPreset('paper')}>Bath tissue (rolls &amp; sheets)</button>
        <span aria-hidden="true">·</span>
        <button type="button" className="text-amber underline" onClick={resetInputs}>Reset</button>
      </div>

      <label className="field-label mt-5 max-w-xl">Item name (optional, for your saved price book)
        <input value={itemName} onChange={(event) => setItemName(event.target.value)} placeholder="Example: whole wheat pasta or laundry pods" />
      </label>

      <div className="mt-4 grid gap-4 lg:grid-cols-2">
        <CostPanel side="a" value={a} mode={mode} result={resultA} onChange={setA} />
        <CostPanel side="b" value={b} mode={mode} result={resultB} onChange={setB} />
      </div>

      <div className="mt-5 border-y border-ink/30 bg-ledger px-4 py-4" aria-live="polite">
        <p className="kicker">COMPARISON RESULT</p>
        {comparison ? <>
          {comparison.isTie ? (
            <h3 className="mt-1 text-lg font-bold">It&apos;s a tie at checkout ({dollars(comparison.winningResult.checkoutUnit, 3)} / {config.unitLabel}).</h3>
          ) : (
            <h3 className="mt-1 text-lg font-bold">Option {comparison.winner} wins at checkout ({dollars(comparison.winningResult.checkoutUnit, 3)} / {config.unitLabel}).</h3>
          )}
          {resultA.valid && resultB.valid ? (
            comparison.isTie ? (
              <p className="mt-1 text-sm">Both options cost the exact same per {config.unitLabel} after instant store coupons.</p>
            ) : (
              <p className="mt-1 text-sm">Option {comparison.winner} costs {dollars(comparison.difference, 3)} less per {config.unitLabel} at the register than {comparison.otherLabel} ({dollars(comparison.otherResult.checkoutUnit, 3)} / {config.unitLabel}).</p>
            )
          ) : (
            <p className="mt-1 text-sm">Only Option {comparison.winner} has a valid size entered right now.</p>
          )}
          <p className="mt-2 text-xs text-ink/70">{resultA.rebate > 0 || resultB.rebate > 0
            ? `If entered rebates clear later: Option A drops to ${dollars(resultA.rebateUnit, 3)} / ${config.unitLabel}; Option B drops to ${dollars(resultB.rebateUnit, 3)} / ${config.unitLabel}.`
            : 'Checkout comparison uses shelf price minus instant store coupons.'}</p>
        </> : <>
          <h3 className="mt-1 text-lg font-bold">Enter a package size greater than zero.</h3>
          <p className="mt-1 text-sm">Add the ounce, volume, count, load, or sheet count for at least one option to compare.</p>
        </>}
      </div>

      <div className="mt-4 flex flex-wrap gap-2">
        <button className="button-primary" type="button" onClick={saveWinner} disabled={!comparison}>Save lowest unit price</button>
        <button className="button-outline" type="button" onClick={shareMath}>Copy link to this math</button>
      </div>
      {feedback && <p className="mt-2 text-xs text-ink/70" aria-live="polite">{feedback}</p>}
      {shareFallback && <p className="mt-1 break-all font-mono text-xs text-navy"><a href={shareFallback}>{shareFallback}</a></p>}

      <section className="mt-8 border-t border-rule pt-6" aria-labelledby="saved-price-targets-title">
        <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h3 id="saved-price-targets-title" className="font-heading text-xl font-bold">My saved price targets</h3>
            <p className="text-sm text-ink/65">Saved in this browser so you can compare future shelf tags against your lowest unit prices.</p>
          </div>
          <div className="flex flex-wrap gap-2">
            <button type="button" className="button-outline" onClick={exportPriceBook}>Export CSV</button>
            <button type="button" className="button-outline text-amber" onClick={() => { setSavedRows([]); setFeedback('Saved price targets cleared.'); }}>Clear list</button>
          </div>
        </div>
        {savedRows.length === 0 ? <p className="mt-4 border border-dashed border-rule p-5 text-center text-sm text-ink/65">No saved targets yet. Compare two items above, then save the lower checkout unit price.</p> : (
          <div className="table-scroll mt-4" role="region" aria-label="Saved price targets" tabIndex={0}>
            <table className="diagnostic-table min-w-[640px]"><thead><tr><th>Item</th><th>Unit price</th><th>Checkout cost</th><th>Saved date</th><th>Action</th></tr></thead><tbody>
              {savedRows.map((row) => <tr key={row.id}>
                <td className="font-semibold">{row.name}</td>
                <td className="font-mono tabular-nums">{row.unitPrice}</td>
                <td className="font-mono tabular-nums">{row.checkoutTotal}</td>
                <td>{row.date || '—'}</td>
                <td><button type="button" className="text-xs font-semibold text-amber underline" aria-label={`Remove ${row.name} from saved price targets`} onClick={() => { setSavedRows((current) => current.filter((item) => item.id !== row.id)); setFeedback('Saved target removed.'); }}>Remove</button></td>
              </tr>)}
            </tbody></table>
          </div>
        )}
      </section>
      <p className="mt-4 text-xs text-ink/65">Only a discount applied at checkout changes the cash you pay now. App rebates remain conditional until they clear. Saved targets stay in this browser.</p>
    </section>
  );
}
