import { Tag } from 'lucide-react';
import { DATA } from '@/lib/data';
import { Button } from '@/components/ui/Button';
export function PromoBanner() {
  const p = DATA.promo; if (!p.enabled) return null;
  return (
    <div className="mx-auto mb-10 flex max-w-3xl flex-col items-center gap-3 rounded-xl2 border border-brand-200 bg-brand-50 px-6 py-5 text-center sm:flex-row sm:text-left">
      <Tag className="h-6 w-6 shrink-0 text-brand" aria-hidden="true" />
      <div className="flex-1"><p className="text-xs font-semibold uppercase tracking-wide text-brand">{p.label}</p><p className="font-display text-lg font-semibold">{p.headline}</p><p className="text-sm text-ink-soft">{p.sub} Code: <b className="rounded bg-white px-1.5 py-0.5 font-mono text-brand">{p.code}</b></p></div>
      <Button href={p.ctaHref} size="md">{p.ctaLabel}</Button>
    </div>
  );
}
