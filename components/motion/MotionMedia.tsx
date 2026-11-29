'use client';
import { useEffect, useRef, useState } from 'react';
import { MOTION, type MotionSlug } from '@/lib/media';
import { cn } from '@/lib/cn';

/**
 * DEV NOTES
 * - Plays /gifs/<slug>.webm (≈90 KB) only while in view (IntersectionObserver, 25%), pauses off-screen.
 * - Poster (.poster.jpg) is the first paint → no layout shift (fixed aspect-ratio via `ratio`).
 * - prefers-reduced-motion: shows poster only. GIF kept as <img> fallback for browsers without WebM.
 * - Hover (pointer devices): translateY(-4px) + shadow-lift, 300ms out-expo.
 */
export function MotionMedia({ slug, ratio = '1600/1020', className, priority, mp4 }: { slug: MotionSlug; ratio?: string; className?: string; priority?: boolean; mp4?: boolean }) {
  const ref = useRef<HTMLVideoElement>(null);
  const [reduced, setReduced] = useState(false);
  useEffect(() => {
    setReduced(window.matchMedia('(prefers-reduced-motion: reduce)').matches);
    const v = ref.current; if (!v) return;
    const io = new IntersectionObserver(([e]) => (e.isIntersecting ? v.play().catch(() => {}) : v.pause()), { threshold: 0.25 });
    io.observe(v); return () => io.disconnect();
  }, []);
  const label = `${MOTION[slug]} — animated demo`;
  return (
    <div className={cn('overflow-hidden rounded-xl2 border border-surface-line bg-brand-50 shadow-card transition duration-300 ease-out-expo hover:-translate-y-1 hover:shadow-lift', className)} style={{ aspectRatio: ratio }}>
      {reduced ? (
        // eslint-disable-next-line @next/next/no-img-element
        <img src={`/gifs/${slug}.poster.jpg`} alt={label} {...(priority ? { fetchPriority: 'high' as const } : { loading: 'lazy' as const })} className="h-full w-full object-cover" />
      ) : (
        <video ref={ref} muted loop playsInline preload={priority ? 'metadata' : 'none'} poster={`/gifs/${slug}.poster.jpg`} aria-label={label} className="h-full w-full object-cover">
          <source src={`/gifs/${slug}.webm`} type="video/webm" />
          {mp4 && <source src={`/gifs/${slug}.mp4`} type="video/mp4" />}
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img src={`/gifs/${slug}.gif`} alt={label} />
        </video>
      )}
    </div>
  );
}
