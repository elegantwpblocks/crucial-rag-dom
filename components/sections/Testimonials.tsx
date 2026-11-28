'use client';
import { useEffect, useState } from 'react';
import { REVIEWS } from '@/lib/content';
/** Renders nothing until REVIEWS has real entries. Auto-advance 6s, paused on hover/focus; dots are buttons. */
export function Testimonials() {
  const [i, setI] = useState(0); const [pause, setPause] = useState(false);
  useEffect(() => { if (pause || REVIEWS.length < 2) return; const t = setInterval(() => setI((v) => (v + 1) % REVIEWS.length), 6000); return () => clearInterval(t); }, [pause]);
  if (!REVIEWS.length) return null;
  const r = REVIEWS[i];
  return (
    <section className="section" aria-label="Customer reviews"><div className="container max-w-2xl text-center" onMouseEnter={() => setPause(true)} onMouseLeave={() => setPause(false)} onFocus={() => setPause(true)} onBlur={() => setPause(false)}>
      <figure aria-live="polite"><blockquote className="font-display text-2xl font-semibold">“{r.quote}”</blockquote><figcaption className="mt-4 text-sm text-ink-muted">{r.name} · {r.role}</figcaption></figure>
      <div className="mt-6 flex justify-center gap-2">{REVIEWS.map((_, n) => <button key={n} aria-label={`Review ${n + 1}`} aria-current={n === i} onClick={() => setI(n)} className={`h-2.5 rounded-full transition-all ${n === i ? 'w-8 bg-brand' : 'w-2.5 bg-brand-200'}`} />)}</div>
    </div></section>
  );
}
