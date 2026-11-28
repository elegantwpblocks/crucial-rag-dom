import { Check, ShieldCheck } from 'lucide-react';
import { DATA } from '@/lib/data';
import { Button } from '@/components/ui/Button';
import { cn } from '@/lib/cn';
const P = DATA.pricing;
/**
 * Exact plans from divimise.com/pricing (edit data.json → pricing.plans). Original price is struck through.
 * Highlighted plan lifts 12px on lg+. CTA opens the Freemius checkout in a new tab.
 */
export function PricingPlans() {
  return (
    <div id="plans" className="scroll-mt-24">
      <div className="grid gap-6 lg:grid-cols-3">
        {P.plans.map((t) => (
          <div key={t.id} className={cn('card relative flex flex-col p-8', t.highlighted && 'border-brand shadow-lift lg:-translate-y-3')}>
            {t.highlighted && <span className="absolute -top-3 left-1/2 -translate-x-1/2 rounded-full bg-brand px-3 py-1 text-xs font-semibold text-white">Most popular</span>}
            <h2 className="text-xl font-semibold">{t.name}</h2>
            <p className="mt-5 flex items-baseline gap-2 font-display"><span className="text-5xl font-bold">${t.price}</span><s className="text-xl text-ink-muted" aria-label={`Regular price $${t.originalPrice}`}>${t.originalPrice}</s></p>
            <p className="mt-1 text-sm text-ink-muted">*{t.billing}</p>
            <ul className="mt-6 flex-1 space-y-3 text-sm">{t.features.map((x) => <li key={x} className="flex gap-2"><Check className="mt-0.5 h-4 w-4 shrink-0 text-success" aria-hidden="true" />{x}</li>)}</ul>
            <Button href={t.checkoutUrl} external variant={t.highlighted ? 'primary' : 'secondary'} className="mt-8 w-full">{P.ctaLabel}</Button>
          </div>))}
      </div>
      <p className="mx-auto mt-10 flex max-w-xl items-center justify-center gap-2 text-center text-ink-soft"><ShieldCheck className="h-5 w-5 shrink-0 text-success" aria-hidden="true" />{P.guaranteeDays}-day money-back guarantee · {P.guaranteeNote}</p>
    </div>
  );
}
