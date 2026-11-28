'use client';
import { useEffect, useState } from 'react';
import { ShieldCheck } from 'lucide-react';
import { Button } from '@/components/ui/Button';
import { DATA, ENTRY_PRICE } from '@/lib/data';
/** Appears after 700px of scroll, hides while the #pricing section is on screen (no duplicate CTAs). Respects iOS safe area. */
export function StickyBuyBar() {
  const [scrolled, setScrolled] = useState(false); const [atPricing, setAtPricing] = useState(false);
  useEffect(() => {
    const on = () => setScrolled(window.scrollY > 700); on(); window.addEventListener('scroll', on, { passive: true });
    const el = document.getElementById('pricing'); const io = el ? new IntersectionObserver(([e]) => setAtPricing(e.isIntersecting), { threshold: 0.05 }) : null; if (el && io) io.observe(el);
    return () => { window.removeEventListener('scroll', on); io?.disconnect(); };
  }, []);
  const show = scrolled && !atPricing;
  return (
    <div aria-hidden={!show} className={`fixed inset-x-0 bottom-0 z-40 border-t border-surface-line bg-white/90 backdrop-blur-xl transition-transform duration-300 ease-out-expo ${show ? 'translate-y-0' : 'translate-y-full'}`} style={{ paddingBottom: 'env(safe-area-inset-bottom, 0px)' }}>
      <div className="container flex items-center justify-between gap-4 py-3">
        <p className="hidden items-center gap-2 text-sm text-ink-soft sm:flex"><ShieldCheck className="h-4 w-4 text-success" aria-hidden="true" />{DATA.pricing.guaranteeDays}-day money-back guarantee</p>
        <p className="font-display font-semibold">Woo Toolbox <span className="text-brand">from ${ENTRY_PRICE}</span></p>
        <Button href="#pricing" tabIndex={show ? 0 : -1}>See plans</Button>
      </div>
    </div>
  );
}
