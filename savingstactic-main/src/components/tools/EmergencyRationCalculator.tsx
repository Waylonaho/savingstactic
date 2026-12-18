'use client';

import { useMemo, useState } from 'react';

export function EmergencyRationCalculator() {
  const [people, setPeople] = useState(2);
  const [days, setDays] = useState(7);
  const [caloriesPerPerson, setCaloriesPerPerson] = useState(2000);
  const estimate = useMemo(() => ({ gallons: people * days, calories: people * days * caloriesPerPerson }), [people, days, caloriesPerPerson]);
  return (
    <section className="tool-shell" aria-labelledby="ration-title">
      <div className="tool-heading"><span className="kicker">PLANNING ESTIMATE</span><h2 id="ration-title">Food and water for a household</h2><p>Enter your household size, planning period, and calorie assumption. This simple estimate does not account for heat, medical needs, pets, cooking, or local emergency guidance.</p></div>
      <div className="grid gap-4 sm:grid-cols-2">
        <label className="field-label">Household people<input type="number" min="1" max="20" value={people} onChange={(event) => setPeople(Math.max(1, Math.min(20, Number(event.target.value) || 1)))} /></label>
        <label className="field-label">Days (3–90)<input type="number" min="3" max="90" value={days} onChange={(event) => setDays(Math.max(3, Math.min(90, Number(event.target.value) || 3)))} /></label>
        <label className="field-label">Calories per person per day<input type="number" min="1200" max="4000" step="100" value={caloriesPerPerson} onChange={(event) => setCaloriesPerPerson(Math.max(1200, Math.min(4000, Number(event.target.value) || 1200)))} /></label>
      </div>
      <div className="mt-5 border-y border-ink/30 bg-ledger px-4 py-4" aria-live="polite">
        <p className="kicker">RATION PLANNING ESTIMATE</p>
        <p className="font-mono text-sm font-bold tabular-nums">Estimated target: {estimate.gallons.toLocaleString()} gallons of water (at 1 gal/person/day) and {estimate.calories.toLocaleString()} total calories.</p>
      </div>
      <p className="mt-3 text-xs text-ink/65">The 1,200 kcal input floor matches the source control and is only a UI bound, not a dietary recommendation. The water figure uses the source’s fixed 1-gallon-per-person-per-day assumption; totals are not a safety standard.</p>
    </section>
  );
}
