'use client';
import { motion, useReducedMotion } from 'framer-motion';
import { ArrowRight, BarChart3, BellRing, Eye, ExternalLink, LayoutGrid, Palette, PhoneCall, Pin, Share2, Truck, Zap, type LucideIcon } from 'lucide-react';
import { DATA, ENTRY_PRICE, comparisonTotals } from '@/lib/data';
import { CountUp } from '@/components/motion/CountUp';
import { Button } from '@/components/ui/Button';
import { Reveal } from '@/components/motion/Reveal';
const ICONS: Record<string, LucideIcon> = { Zap, Palette, BellRing, Eye, BarChart3, Pin, Truck, Share2, PhoneCall, LayoutGrid };
const C = DATA.comparison;
/**
 * PLAN: left = the "shopping list" (one row per plugin you would otherwise buy, with the Woo Toolbox features it replaces and a source link);
 * right (sticky on lg) = the verdict: struck-through total → animated bars (scaled to price) → Woo Toolbox price → savings → one CTA.
 * Motion: rows reveal on scroll (stagger 40ms); bars grow 0→width over 0.9s when in view; total counts up. All disabled under reduced motion.
 * Numbers come only from data.json (sum of items vs. cheapest plan) — nothing is hard-coded.
 */
export function PriceComparison() {
  const t = comparisonTotals(); const r = useReducedMotion();
  const bar = (w: number, cls: string) => <motion.div className={`h-3 rounded-full ${cls}`} initial={r ? false : { width: 0 }} whileInView={{ width: `${w}%` }} viewport={{ once: true }} transition={{ duration: 0.9, ease: [0.16, 1, 0.3, 1] }} />;
  return (
    <section className="section" aria-labelledby="compare-h"><div className="container">
      <Reveal className="mx-auto max-w-3xl text-center"><span className="eyebrow">{C.eyebrow}</span><h2 id="compare-h" className="mt-4 text-display-lg">{C.title}</h2><p className="mt-4 text-lg text-ink-soft">{C.sub}</p></Reveal>
      <div className="mt-14 grid grid-cols-1 gap-8 lg:grid-cols-[minmax(0,1.5fr)_minmax(0,1fr)] lg:items-start">
        <ul className="min-w-0 space-y-3">
          {C.items.map((i, n) => { const Icon = ICONS[i.icon] ?? Zap; return (
            <li key={i.plugin} className="min-w-0"><Reveal delay={Math.min(n, 5) * 0.04}>
              <div className="card card-hover flex items-center gap-4 p-4">
                <span className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-brand-50 text-brand"><Icon className="h-5 w-5" aria-hidden="true" /></span>
                <div className="min-w-0 flex-1">
                  <p className="flex flex-wrap gap-1.5">{i.features.map((f) => <span key={f} className="rounded-full bg-brand-50 px-2 py-0.5 text-xs font-semibold text-brand">{f}</span>)}</p>
                  <a href={i.url} target="_blank" rel="noopener noreferrer nofollow" className="mt-1 flex items-start gap-1 text-sm text-ink-soft hover:text-brand"><span className="hidden min-w-0 break-words sm:inline">{i.plugin} · {i.vendor}</span><ExternalLink className="mt-1 hidden h-3 w-3 shrink-0 sm:block" aria-hidden="true" /></a>
                </div>
                <p className="shrink-0 text-right font-display text-lg font-bold">{C.currency}{i.price}<span className="block text-xs font-medium text-ink-muted">per year</span></p>
              </div>
            </Reveal></li>); })}
        </ul>
        <Reveal delay={0.1}>
          <aside className="card p-8 lg:sticky lg:top-24" aria-label="Savings summary">
            <p className="text-sm font-semibold text-ink-muted">{t.plugins} plugins bought separately</p>
            <p className="font-display text-4xl font-bold text-ink-muted line-through decoration-2">{C.currency}<CountUp value={t.total} /></p>
            <div className="mt-6 space-y-5" aria-hidden="true">
              <div><div className="mb-1 flex justify-between text-xs font-medium text-ink-muted"><span>Separate plugins</span><span>{C.currency}{t.total}</span></div>{bar(100, 'bg-ink-muted/40')}</div>
              <div><div className="mb-1 flex justify-between text-xs font-semibold text-brand"><span>Woo Toolbox</span><span>{C.currency}{ENTRY_PRICE}</span></div>{bar(Math.max((ENTRY_PRICE / t.total) * 100, 3), 'bg-brand-gradient')}</div>
            </div>
            <p className="mt-8 text-sm font-semibold text-brand">Woo Toolbox, all {t.features} features</p>
            <p className="font-display text-6xl font-bold text-brand">{C.currency}{ENTRY_PRICE}</p>
            <p className="mt-3 inline-flex items-center rounded-full bg-success/10 px-3 py-1 text-sm font-semibold text-success">You save {C.currency}{t.saved} ({t.percent}%)</p>
            <Button href="/pricing" size="lg" className="mt-6 w-full">Get Woo Toolbox for {C.currency}{ENTRY_PRICE} <ArrowRight className="h-4 w-4" aria-hidden="true" /></Button>
            <p className="mt-3 text-center text-xs text-ink-muted">{DATA.pricing.guaranteeDays}-day money-back guarantee</p>
          </aside>
        </Reveal>
      </div>
      <p className="mx-auto mt-8 max-w-3xl text-center text-xs text-ink-muted">{C.footnote}</p>
    </div></section>
  );
}
