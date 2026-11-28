'use client';
import { useMemo, useState } from 'react';
import { Search } from 'lucide-react';
import { CATS, EXTENSIONS, type Cat } from '@/lib/content';
import { MotionMedia } from '@/components/motion/MotionMedia';
import { Reveal } from '@/components/motion/Reveal';
import { cn } from '@/lib/cn';
/**
 * Live search (name+description) + category chips (aria-pressed). Result count is an aria-live region.
 * Cards keep stable ids (#slug) so /extensions#buy-now deep links from the Home page work.
 * Hover: card lifts 4px (card-hover); each demo plays only while in view (MotionMedia).
 */
export function ExtensionsExplorer() {
  const [q, setQ] = useState(''); const [cat, setCat] = useState<Cat | 'All'>('All');
  const list = useMemo(() => EXTENSIONS.filter((e) => (cat === 'All' || e.cat === cat) && `${e.name} ${e.blurb}`.toLowerCase().includes(q.trim().toLowerCase())), [q, cat]);
  return (
    <div>
      <div className="mx-auto max-w-xl"><label className="relative block"><span className="sr-only">Search extensions</span><Search className="absolute left-4 top-3.5 h-5 w-5 text-ink-muted" aria-hidden="true" /><input type="search" value={q} onChange={(e) => setQ(e.target.value)} placeholder="Search extensions, e.g. “stock”, “checkout”…" className="w-full rounded-xl border border-surface-line bg-white py-3 pl-12 pr-4 shadow-card focus:border-brand" /></label></div>
      <div className="mt-5 flex flex-wrap justify-center gap-2" role="group" aria-label="Filter by category">
        {(['All', ...CATS] as const).map((c) => <button key={c} aria-pressed={cat === c} onClick={() => setCat(c)} className={cn('rounded-full px-4 py-2 text-sm font-semibold transition', cat === c ? 'bg-brand text-white shadow-card' : 'bg-white text-ink-soft ring-1 ring-surface-line hover:text-brand')}>{c}</button>)}
      </div>
      <p className="mt-4 text-center text-sm text-ink-muted" aria-live="polite">{list.length} of {EXTENSIONS.length} extensions</p>
      <ul className="mt-8 grid gap-8 md:grid-cols-2">
        {list.map((e, i) => (
          <li key={e.slug} id={e.slug}><Reveal delay={(i % 2) * 0.08} className="h-full"><article className="card card-hover flex h-full flex-col p-4">
            {e.motion && <MotionMedia slug={e.motion} className="!shadow-none hover:!translate-y-0" />}
            <div className="flex items-start gap-3 p-3 pt-5"><span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-brand-50 text-brand"><e.icon className="h-5 w-5" aria-hidden="true" /></span><div><p className="text-xs font-semibold uppercase tracking-wide text-brand">{e.cat}</p><h2 className="text-xl font-semibold">{e.name}</h2><p className="mt-1 text-ink-soft">{e.blurb}</p></div></div>
          </article></Reveal></li>))}
      </ul>
      {!list.length && <p className="mt-12 text-center text-ink-soft">No extension matches “{q}”. Try “stock”, “price” or “cart”.</p>}
    </div>
  );
}
