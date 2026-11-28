'use client';
import { useState } from 'react';
import { MotionMedia } from '@/components/motion/MotionMedia';
import { MOTION, type MotionSlug } from '@/lib/media';
import { SHOWCASE } from '@/lib/content';
import { cn } from '@/lib/cn';
/** Tabs (WAI-ARIA): ←/→ move focus, panel swaps with a 200ms fade. Each demo plays only while visible. */
export function ShowcaseTabs() {
  const [a, setA] = useState<MotionSlug>(SHOWCASE[0]);
  const onKey = (e: React.KeyboardEvent, i: number) => {
    if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
    const n = SHOWCASE[(i + (e.key === 'ArrowRight' ? 1 : -1) + SHOWCASE.length) % SHOWCASE.length];
    setA(n); document.getElementById(`tab-${n}`)?.focus();
  };
  return (
    <div className="mt-12">
      <div role="tablist" aria-label="Feature demos" className="flex flex-wrap justify-center gap-2">
        {SHOWCASE.map((s, i) => (
          <button key={s} id={`tab-${s}`} role="tab" aria-selected={a === s} aria-controls="showcase-panel" tabIndex={a === s ? 0 : -1} onKeyDown={(e) => onKey(e, i)} onClick={() => setA(s)}
            className={cn('rounded-full px-4 py-2 text-sm font-semibold transition', a === s ? 'bg-brand text-white shadow-card' : 'bg-white text-ink-soft ring-1 ring-surface-line hover:text-brand')}>{MOTION[s]}</button>))}
      </div>
      <div id="showcase-panel" role="tabpanel" aria-labelledby={`tab-${a}`} className="mx-auto mt-8 max-w-4xl"><MotionMedia key={a} slug={a} ratio={a.startsWith('product-') ? '1286/577' : undefined} className="animate-[fade_.2s_ease-out]" /></div>
    </div>
  );
}
