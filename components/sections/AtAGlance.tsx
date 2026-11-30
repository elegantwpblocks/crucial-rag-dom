'use client';
import Link from 'next/link';
import { motion, useReducedMotion } from 'framer-motion';
import { ArrowRight, Check, Layers, LayoutGrid, Package, ShieldCheck, type LucideIcon } from 'lucide-react';
import { CountUp } from '@/components/motion/CountUp';
import { DATA, comparisonTotals } from '@/lib/data';
import { EXTENSIONS } from '@/lib/content';

const G = DATA.glance;
const ICONS: Record<string, LucideIcon> = { Layers, LayoutGrid, Package, ShieldCheck };
const view = { once: true, amount: 0.8 } as const;

/** 11 dots light up one after another (70 ms stagger). */
function Dots({ n }: { n: number }) {
  const r = useReducedMotion();
  return (
    <div className="flex flex-wrap gap-1.5" aria-hidden="true">
      {Array.from({ length: n }, (_, i) => (
        <motion.span key={i} className="h-2.5 w-2.5 rounded-full" initial={r ? false : { backgroundColor: '#c6cdff', scale: 0.6 }} whileInView={{ backgroundColor: '#2130b7', scale: 1 }} viewport={view} transition={{ delay: 0.25 + i * 0.07, duration: 0.3 }} />
      ))}
    </div>
  );
}
/** Two mini product-card glyphs (grid + carousel) slide in from opposite sides. */
function Cards() {
  const r = useReducedMotion();
  const glyph = (dir: number, label: string, delay: number) => (
    <motion.div className="text-center" initial={r ? false : { opacity: 0, x: 18 * dir }} whileInView={{ opacity: 1, x: 0 }} viewport={view} transition={{ delay, duration: 0.5, ease: [0.16, 1, 0.3, 1] }}>
      <div className="w-12 rounded-lg border border-brand-200 bg-white p-1 shadow-card"><div className="h-5 rounded bg-brand-100" /><div className="mt-1 h-1 w-8 rounded bg-brand-200" /><div className="mt-1 h-1 w-5 rounded bg-brand" /></div>
      <span className="mt-1 block text-[10px] font-medium text-ink-muted">{label}</span>
    </motion.div>
  );
  return <div className="flex gap-3" aria-hidden="true">{glyph(-1, 'Grid', 0.2)}{glyph(1, 'Carousel', 0.35)}</div>;
}
/** Ten gray plugin squares fade out while one brand square (the toolbox) pops in. */
function Stack({ n }: { n: number }) {
  const r = useReducedMotion();
  return (
    <div className="flex items-center gap-2" aria-hidden="true">
      <div className="flex max-w-[132px] flex-wrap gap-1">{Array.from({ length: n }, (_, i) => <motion.span key={i} className="h-3 w-3 rounded-sm bg-ink-muted/40" initial={r ? false : { opacity: 1 }} whileInView={{ opacity: 0.25 }} viewport={view} transition={{ delay: 0.3 + i * 0.06, duration: 0.3 }} />)}</div>
      <ArrowRight className="h-4 w-4 shrink-0 text-ink-muted" />
      <motion.span className="flex h-7 w-7 shrink-0 items-center justify-center rounded-lg bg-brand text-white shadow-card" initial={r ? false : { scale: 0 }} whileInView={{ scale: 1 }} viewport={view} transition={{ delay: 1.0, type: 'spring', stiffness: 380, damping: 14 }}><Check className="h-4 w-4" /></motion.span>
    </div>
  );
}
/** Refund ring fills 0 → 100% (a full 30-day window). */
function Ring() {
  const r = useReducedMotion(); const C = 2 * Math.PI * 22;
  return (
    <svg width="56" height="56" viewBox="0 0 56 56" aria-hidden="true" className="-rotate-90">
      <circle cx="28" cy="28" r="22" fill="none" stroke="#dfe4ff" strokeWidth="6" />
      <motion.circle cx="28" cy="28" r="22" fill="none" stroke="#2130b7" strokeWidth="6" strokeLinecap="round" strokeDasharray={C} initial={r ? false : { strokeDashoffset: C }} whileInView={{ strokeDashoffset: 0 }} viewport={view} transition={{ delay: 0.3, duration: 1.3, ease: 'easeOut' }} />
    </svg>
  );
}

/**
 * DEV NOTES
 * - Floating card overlaps the hero (-mt-10, z-10). Tiles are separated by 1px gaps over a line-colored background (no per-tile border logic).
 * - Mobile: 2 columns; lg: 4. Numbers scale text-4xl → 6xl. Tiles stagger in (80 ms) when scrolled into view.
 * - Icon badge has a slow CSS ping; the extension ticker (aria-hidden, duplicated list) scrolls via the `marquee` animation and pauses on hover.
 * - prefers-reduced-motion: no stagger/slide/fill, count-up shows the final value, ticker is static (motion-reduce:animate-none).
 * - All copy/numbers come from data.json → glance. `source: "comparison"` takes the plugin count from the price-comparison data; {total} in text = its sum.
 */
export function AtAGlance() {
  const r = useReducedMotion(); const t = comparisonTotals();
  return (
    <section aria-labelledby="glance-h" className="relative z-10 -mt-10 pb-4 sm:-mt-12">
      <div className="container">
        <div className="overflow-hidden rounded-xl3 border border-surface-line bg-white shadow-lift">
          <div className="h-1 bg-brand-gradient" />
          <div className="flex items-center justify-between gap-4 px-6 pb-2 pt-5 md:px-7">
            <h2 id="glance-h" className="font-display text-sm font-semibold uppercase tracking-[0.14em] text-ink-soft">{G.title}</h2>
            <Link href={G.linkHref} className="group hidden items-center gap-1 text-sm font-semibold text-brand sm:inline-flex">{G.linkLabel}<ArrowRight className="h-4 w-4 transition group-hover:translate-x-1" aria-hidden="true" /></Link>
          </div>
          <ul className="mt-3 grid grid-cols-2 gap-px bg-surface-line lg:grid-cols-4">
            {G.items.map((it, i) => {
              const Icon = ICONS[it.icon]; const value = 'source' in it && it.source === 'comparison' ? t.plugins : it.value;
              return (
                <motion.li key={it.label} className="flex flex-col gap-3 bg-white p-5 md:p-7" initial={r ? false : { opacity: 0, y: 22 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true, amount: 0.3 }} transition={{ delay: i * 0.08, duration: 0.6, ease: [0.16, 1, 0.3, 1] }}>
                  <div className="flex items-center gap-3">
                    <span className="relative flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-brand-50 text-brand">
                      <span aria-hidden="true" className="absolute inset-0 animate-ping rounded-xl bg-brand/20 opacity-40 [animation-duration:3.2s] motion-reduce:animate-none" />
                      {Icon && <Icon className="relative h-5 w-5" aria-hidden="true" />}
                    </span>
                    <p className="text-sm font-semibold leading-tight">{it.label}</p>
                  </div>
                  <p className="font-display text-4xl font-bold leading-none tracking-tight text-brand sm:text-5xl lg:text-6xl"><CountUp value={value} suffix={'suffix' in it ? it.suffix : ''} /></p>
                  <p className="text-sm leading-snug text-ink-soft">{it.text.replace('{total}', `$${t.total}`)}</p>
                  <div className="mt-auto pt-2">{it.visual === 'dots' ? <Dots n={value} /> : it.visual === 'cards' ? <Cards /> : it.visual === 'stack' ? <Stack n={value} /> : <Ring />}</div>
                </motion.li>
              );
            })}
          </ul>
        </div>
        <div aria-hidden="true" className="relative mt-8 overflow-hidden [mask-image:linear-gradient(90deg,transparent,#000_10%,#000_90%,transparent)]">
          <div className="flex w-max animate-marquee gap-3 py-1 hover:[animation-play-state:paused] motion-reduce:animate-none">
            {[...EXTENSIONS, ...EXTENSIONS].map((e, i) => <span key={i} className="inline-flex items-center gap-2 rounded-full border border-surface-line bg-white px-4 py-2 text-sm font-medium text-ink-soft shadow-card"><e.icon className="h-4 w-4 text-brand" />{e.name}</span>)}
          </div>
        </div>
      </div>
    </section>
  );
}
