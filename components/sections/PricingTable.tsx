'use client';
import { useState } from 'react';
import { Check, ShieldCheck } from 'lucide-react';
import { PRICING } from '@/lib/pricing';
import { EXTENSIONS, MODULES } from '@/lib/content';
import { Button } from '@/components/ui/Button';
import { cn } from '@/lib/cn';

const money = (n: number) => `${PRICING.currency}${n.toLocaleString()}`;
/**
 * DEV NOTES
 * - Billing switch is a real role="switch" button (Space/Enter). Annual is the default; lifetime reveals "= N years of annual" as price anchor.
 * - Middle tier is visually lifted (-translate-y-3 on lg) and badged: decoy/anchor pattern.
 * - Every plan has the same CTA label; one exit point per card; last page CTA scrolls back to #plans.
 * - Matrix is a semantic <table> (scope attributes, sr-only caption); scrolls inside its own container on mobile.
 */
export function PricingTable() {
  const [life, setLife] = useState(false);
  const rows: [string, (t: (typeof PRICING.tiers)[number]) => string][] = [
    ['Sites', (t) => t.sites], ['Updates', () => (life ? 'Lifetime' : '1 year')], ['Support', () => 'Docs + contact form'],
  ];
  return (
    <div id="plans" className="scroll-mt-24">
      {!PRICING.confirmed && <p role="status" className="mx-auto mb-8 max-w-xl rounded-xl bg-warn/15 px-4 py-2 text-center text-sm font-medium text-ink">Preview pricing — final plans and prices coming soon.</p>}
      <div className="flex items-center justify-center gap-3 text-sm font-semibold">
        <span className={cn(!life ? 'text-brand' : 'text-ink-muted')}>Annual</span>
        <button role="switch" aria-checked={life} aria-label="Switch to lifetime pricing" onClick={() => setLife(!life)} className={cn('relative h-7 w-12 rounded-full transition-colors', life ? 'bg-brand' : 'bg-brand-200')}><span className={cn('absolute top-1 h-5 w-5 rounded-full bg-white shadow transition-all duration-200', life ? 'left-6' : 'left-1')} /></button>
        <span className={cn(life ? 'text-brand' : 'text-ink-muted')}>Lifetime</span>
      </div>
      <div className="mt-12 grid gap-6 lg:grid-cols-3">
        {PRICING.tiers.map((t) => (
          <div key={t.id} className={cn('card relative flex flex-col p-8', 'popular' in t && t.popular && 'border-brand shadow-lift lg:-translate-y-3')}>
            {'popular' in t && t.popular && <span className="absolute -top-3 left-1/2 -translate-x-1/2 rounded-full bg-brand px-3 py-1 text-xs font-semibold text-white">Most popular</span>}
            <h2 className="text-xl font-semibold">{t.name}</h2><p className="text-sm text-ink-muted">{t.sites}</p>
            <p className="mt-6 font-display text-5xl font-bold" aria-live="polite">{money(life ? t.lifetime : t.annual)}<span className="ml-1 text-base font-medium text-ink-muted">{life ? 'one-time' : '/ year'}</span></p>
            <p className="mt-1 h-5 text-sm text-ink-muted">{life ? `Pay once — equal to ${Math.round(t.lifetime / t.annual)} years of annual` : 'Renews yearly'}</p>
            <ul className="mt-6 flex-1 space-y-2 text-sm">{['All 11 extensions', 'Both Divi modules', life ? 'Lifetime updates' : '1 year of updates'].map((x) => <li key={x} className="flex gap-2"><Check className="h-4 w-4 shrink-0 text-success" aria-hidden="true" />{x}</li>)}</ul>
            <Button href={t.checkout} variant={'popular' in t && t.popular ? 'primary' : 'secondary'} className="mt-8 w-full">Get {t.name}</Button>
          </div>))}
      </div>
      {PRICING.refundDays && <p className="mx-auto mt-10 flex max-w-xl items-center justify-center gap-2 text-center text-ink-soft"><ShieldCheck className="h-5 w-5 shrink-0 text-success" aria-hidden="true" />{PRICING.refundDays}-day money-back guarantee on every plan.</p>}
      <div className="mt-16 overflow-x-auto rounded-xl2 border border-surface-line bg-white">
        <table className="w-full min-w-[620px] text-left text-sm"><caption className="sr-only">What each plan includes</caption>
          <thead className="bg-surface-alt"><tr><th scope="col" className="p-4">Included</th>{PRICING.tiers.map((t) => <th key={t.id} scope="col" className="p-4 text-center">{t.name}</th>)}</tr></thead>
          <tbody>
            {rows.map(([l, f]) => <tr key={l} className="border-t border-surface-line"><th scope="row" className="p-4 font-medium">{l}</th>{PRICING.tiers.map((t) => <td key={t.id} className="p-4 text-center">{f(t)}</td>)}</tr>)}
            {[...MODULES.map((m) => m.name + ' module'), ...EXTENSIONS.map((e) => e.name)].map((n) => <tr key={n} className="border-t border-surface-line"><th scope="row" className="p-4 font-medium">{n}</th>{PRICING.tiers.map((t) => <td key={t.id} className="p-4 text-center text-success"><Check className="mx-auto h-4 w-4" aria-label="Included" /></td>)}</tr>)}
          </tbody></table>
      </div>
    </div>
  );
}
