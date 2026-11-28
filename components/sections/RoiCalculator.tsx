'use client';
import { useState } from 'react';
import { DATA, ENTRY_PRICE } from '@/lib/data';
const R = DATA.wooToolbox.roi; const D = R.defaults;
const fmt = (n: number) => `$${Math.round(n).toLocaleString('en-US')}`;
/**
 * Model (all inputs adjustable, defaults in data.json → wooToolbox.roi):
 *   carts = orders ÷ (1 − abandonment) · abandoned = carts − orders · recovered = abandoned × winBack%
 *   extra revenue / year = recovered × AOV × 12 · multiple = extra revenue ÷ plan price · payback = price ÷ (monthly extra ÷ 30)
 * Sliders are native <input type=range> (keyboard + screen-reader friendly); result is an aria-live region.
 */
export function RoiCalculator() {
  const [orders, setOrders] = useState<number>(D.orders); const [aov, setAov] = useState<number>(D.aov); const [ab, setAb] = useState<number>(D.abandonment); const [win, setWin] = useState<number>(D.winBack);
  const carts = orders / (1 - ab / 100); const recovered = (carts - orders) * (win / 100);
  const monthly = recovered * aov; const yearly = monthly * 12; const mult = yearly / ENTRY_PRICE; const payback = monthly > 0 ? Math.max(1, Math.ceil(ENTRY_PRICE / (monthly / 30))) : null;
  const S = ({ id, label, value, set, min, max, step, show }: { id: string; label: string; value: number; set: (n: number) => void; min: number; max: number; step: number; show: string }) => (
    <div><label htmlFor={id} className="flex justify-between text-sm font-medium">{label}<output htmlFor={id} className="font-bold text-brand">{show}</output></label>
      <input id={id} type="range" min={min} max={max} step={step} value={value} onChange={(e) => set(+e.target.value)} className="mt-2 w-full accent-brand" /></div>);
  return (
    <div className="card mx-auto grid max-w-4xl gap-10 p-8 md:grid-cols-2 md:p-10">
      <div className="space-y-7">
        <S id="roi-orders" label="Orders per month" value={orders} set={setOrders} min={10} max={3000} step={10} show={orders.toLocaleString()} />
        <S id="roi-aov" label="Average order value" value={aov} set={setAov} min={10} max={400} step={5} show={`$${aov}`} />
        <S id="roi-ab" label="Cart abandonment rate" value={ab} set={setAb} min={40} max={90} step={1} show={`${ab}%`} />
        <S id="roi-win" label="Abandoned carts you win back" value={win} set={setWin} min={0.5} max={10} step={0.5} show={`${win}%`} />
      </div>
      <div className="flex flex-col justify-center rounded-xl2 bg-brand-50 p-6 text-center" aria-live="polite">
        <p className="text-sm font-medium text-ink-soft">Estimated extra revenue per year</p>
        <p className="font-display text-5xl font-bold text-brand">{fmt(yearly)}</p>
        <p className="mt-2 text-sm text-ink-soft">≈ {Math.round(recovered).toLocaleString()} extra orders a month · {fmt(monthly)}/month</p>
        <dl className="mt-6 grid grid-cols-2 gap-3 text-sm"><div className="rounded-xl bg-white p-3"><dt className="text-ink-muted">Return on ${ENTRY_PRICE} plan</dt><dd className="font-display text-xl font-bold">{mult >= 1 ? `${mult.toFixed(0)}×` : '<1×'}</dd></div><div className="rounded-xl bg-white p-3"><dt className="text-ink-muted">Pays for itself in</dt><dd className="font-display text-xl font-bold">{payback ? `${payback} day${payback === 1 ? '' : 's'}` : '—'}</dd></div></dl>
      </div>
      <details className="md:col-span-2 text-sm text-ink-soft"><summary className="cursor-pointer font-semibold text-ink">How this is calculated</summary><p className="mt-2">{R.note} Average abandonment source: <a className="text-brand underline" href={R.sourceUrl} target="_blank" rel="noopener noreferrer">{R.sourceLabel}</a>.</p></details>
    </div>
  );
}
