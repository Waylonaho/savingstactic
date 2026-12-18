import { CvsThresholdCalculator } from './CvsThresholdCalculator';
import { EmergencyRationCalculator } from './EmergencyRationCalculator';
import { PriceBookTool } from './PriceBookTool';
import { SavingsLedgerTool } from './SavingsLedgerTool';
import { UnitPriceCalculator } from './UnitPriceCalculator';

const tools = {
  'grocery-unit-price-calculator.html': UnitPriceCalculator,
  'free-grocery-price-book-template.html': PriceBookTool,
  'grocery-rebate-and-savings-ledger.html': SavingsLedgerTool,
  'emergency-food-water-calculator.html': EmergencyRationCalculator,
  'cvs-98-percent-rule-calculator.html': CvsThresholdCalculator
} as const;

export function ToolEmbed({ slug }: { slug: string }) {
  const Component = tools[slug as keyof typeof tools];
  return Component ? <Component /> : null;
}
