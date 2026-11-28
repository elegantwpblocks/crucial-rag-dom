'use client';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useMemo, useState } from 'react';
import { Search, X } from 'lucide-react';
import type { DocMeta } from '@/lib/docs';
import { cn } from '@/lib/cn';

type Cat = { id: string; label: string };
/**
 * DEV NOTES
 * - Search field sits ABOVE the two-column layout. It filters the left sidebar live (title + description + headings + setting names).
 * - Sidebar: sticky on lg+ (top-24, scrolls internally); on mobile it collapses into a <details> disclosure.
 * - Active doc: aria-current="page" + brand tint. "/" focuses search (when not typing in a field).
 */
export function DocsShell({ docs, cats, placeholder, title, children }: { docs: DocMeta[]; cats: Cat[]; placeholder: string; title: string; children: React.ReactNode }) {
  const [q, setQ] = useState(''); const path = usePathname();
  const hits = useMemo(() => {
    const s = q.trim().toLowerCase(); if (!s) return docs;
    return docs.map((d) => ({ d, score: (d.title.toLowerCase().includes(s) ? 3 : 0) + (d.description.toLowerCase().includes(s) ? 2 : 0) + (d.keywords.toLowerCase().includes(s) ? 1 : 0) })).filter((x) => x.score).sort((a, b) => b.score - a.score).map((x) => x.d);
  }, [q, docs]);
  const nav = (
    <nav aria-label="Documentation">
      {q && <p className="mb-3 text-xs font-medium text-ink-muted" aria-live="polite">{hits.length} result{hits.length === 1 ? '' : 's'}</p>}
      {cats.map((c) => { const items = hits.filter((d) => d.category === c.id); if (!items.length) return null; return (
        <div key={c.id} className="mb-5"><p className="mb-2 px-3 text-xs font-semibold uppercase tracking-wider text-ink-muted">{c.label} <span className="font-normal">({items.length})</span></p>
          <ul className="space-y-0.5">{items.map((d) => { const href = `/docs/${d.category}/${d.slug}`; const on = path === href; return (
            <li key={href}><Link href={href} aria-current={on ? 'page' : undefined} className={cn('block rounded-lg px-3 py-2 text-sm leading-snug transition-colors', on ? 'bg-brand-50 font-semibold text-brand' : 'text-ink-soft hover:bg-surface-alt hover:text-brand')}>{d.title}</Link></li>); })}</ul></div>); })}
      {!hits.length && <p className="px-3 text-sm text-ink-soft">No docs match “{q}”.</p>}
    </nav>
  );
  return (
    <div className="container pb-24 pt-28 md:pt-32">
      <div className="mx-auto max-w-2xl">
        <p className="text-center font-display text-sm font-semibold uppercase tracking-wider text-brand">{title}</p>
        <label className="relative mt-3 block"><span className="sr-only">Search documentation</span><Search className="absolute left-4 top-3.5 h-5 w-5 text-ink-muted" aria-hidden="true" />
          <input type="search" value={q} onChange={(e) => setQ(e.target.value)} placeholder={placeholder} className="w-full rounded-xl border border-surface-line bg-white py-3 pl-12 pr-10 shadow-card focus:border-brand" />
          {q && <button type="button" aria-label="Clear search" onClick={() => setQ('')} className="absolute right-3 top-3 rounded p-1 text-ink-muted hover:text-brand"><X className="h-5 w-5" /></button>}
        </label>
      </div>
      <div className="mt-10 grid gap-10 lg:grid-cols-[280px_minmax(0,1fr)]">
        <aside>
          <details className="lg:hidden rounded-xl border border-surface-line bg-white p-3"><summary className="cursor-pointer font-semibold">All documentation</summary><div className="mt-3">{nav}</div></details>
          <div className="sticky top-24 hidden max-h-[calc(100vh-7rem)] overflow-y-auto pr-2 lg:block">{nav}</div>
        </aside>
        <div className="min-w-0">{children}</div>
      </div>
    </div>
  );
}
