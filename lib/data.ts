import data from '@/data.json';
/** All editable content lives in /data.json (project root). Edit it; no code changes needed. */
export const DATA = data;
export const PLANS = data.pricing.plans;
export const ENTRY_PRICE = Math.min(...PLANS.map((p) => p.price));
export function comparisonTotals() {
  const total = data.comparison.items.reduce((s, i) => s + i.price, 0);
  const saved = total - ENTRY_PRICE;
  return { total, saved, percent: Math.round((saved / total) * 100), plugins: data.comparison.items.length, features: data.comparison.items.reduce((s, i) => s + i.features.length, 0) };
}
