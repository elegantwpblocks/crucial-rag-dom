'use client';
import { animate, useInView, useReducedMotion } from 'framer-motion';
import { useEffect, useRef } from 'react';
/** Counts 0→value over 1.2s when scrolled into view; renders final value instantly if reduced motion. */
export function CountUp({ value, suffix = '' }: { value: number; suffix?: string }) {
  const ref = useRef<HTMLSpanElement>(null); const inView = useInView(ref, { once: true }); const r = useReducedMotion();
  useEffect(() => { if (!inView || !ref.current) return; if (r) { ref.current.textContent = value + suffix; return; }
    const c = animate(0, value, { duration: 1.2, ease: 'easeOut', onUpdate: (v) => { if (ref.current) ref.current.textContent = Math.round(v) + suffix; } }); return () => c.stop(); }, [inView, r, value, suffix]);
  return <span ref={ref}>{r ? value + suffix : '0' + suffix}</span>;
}
