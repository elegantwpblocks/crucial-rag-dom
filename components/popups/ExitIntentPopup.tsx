'use client';
import { useCallback, useEffect, useRef, useState } from 'react';
import { ArrowRight, Check, Sparkles, X } from 'lucide-react';
import { DATA, ENTRY_PRICE } from '@/lib/data';
import { EXTENSIONS, MODULES } from '@/lib/content';
import { Button } from '@/components/ui/Button';
import { useCountdown } from '@/components/topbars';
import { PixelText } from './PixelText';

/**
 * ExitIntentPopup — Cyber Monday modal. Fires when the cursor leaves the top
 * of the viewport (fine pointers, after an 8s dwell) or after 25s on touch
 * devices. Once shown, a timed cookie (1 hour) keeps it away — closing the
 * popup or clicking "No thanks" starts no new timer, the same cookie covers
 * both. The backdrop is inert: outside clicks do not close the dialog.
 * Full dialog semantics: focus moved in, Tab trapped, Esc closes,
 * focus restored on exit, body scroll locked while open.
 */

const pad = (n: number) => String(n).padStart(2, '0');

const COOKIE_MAX_AGE = 60 * 60; // 1 hour

function hasShownCookie(id: string) {
  return document.cookie.split('; ').some((c) => c.startsWith(`divimise:popup-shown:${id}=`));
}

function setShownCookie(id: string) {
  document.cookie = `divimise:popup-shown:${id}=1; max-age=${COOKIE_MAX_AGE}; path=/; samesite=lax`;
}

function Countdown({ endsAt }: { endsAt: string }) {
  const { days, hours, minutes, seconds } = useCountdown(endsAt);
  const units: [string, string][] = [
    [pad(days), 'days'],
    [pad(hours), 'hrs'],
    [pad(minutes), 'mins'],
    [pad(seconds), 'secs'],
  ];
  return (
    <div role="timer" aria-label={`Offer ends in ${days} days ${hours} hours ${minutes} minutes`}>
      <p className="text-[11px] font-semibold uppercase tracking-wider text-brand-300">Offer ends in</p>
      <div className="mt-2 flex gap-2">
        {units.map(([value, label]) => (
          <div key={label} className="min-w-[3rem] rounded-lg bg-white/10 px-2 py-1.5 text-center">
            <span key={value} className="animate-tick block font-mono text-lg font-semibold tabular-nums text-white">
              {value}
            </span>
            <span className="block text-[10px] uppercase tracking-wide text-white/60">{label}</span>
          </div>
        ))}
      </div>
    </div>
  );
}

export function ExitIntentPopup() {
  const t = DATA.promo.topbar;
  const [open, setOpen] = useState(false);
  const dialogRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!DATA.promo.enabled || !DATA.promo.popup.enabled) return;
    if (hasShownCookie(t.id)) return;
    if (new Date(t.endsAt).getTime() < Date.now()) return;
    const mountedAt = Date.now();
    const show = () => {
      if (hasShownCookie(t.id)) return;
      if (Date.now() - mountedAt < 8000) return;
      setShownCookie(t.id);
      setOpen(true);
    };
    const onOut = (e: MouseEvent) => {
      if (!e.relatedTarget && e.clientY <= 0) show();
    };
    const fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
    if (fine) document.addEventListener('mouseout', onOut);
    const fallback = fine ? undefined : window.setTimeout(show, 25000);
    return () => {
      if (fine) document.removeEventListener('mouseout', onOut);
      if (fallback) clearTimeout(fallback);
    };
  }, [t.id, t.endsAt]);
  const close = useCallback(() => setOpen(false), []);

  useEffect(() => {
    if (!open) return;
    const previous = document.activeElement as HTMLElement | null;
    document.body.style.overflow = 'hidden';
    dialogRef.current?.focus();
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') close();
      if (e.key === 'Tab' && dialogRef.current) {
        const focusables = dialogRef.current.querySelectorAll<HTMLElement>('a[href], button:not([disabled])');
        if (!focusables.length) return;
        const first = focusables[0];
        const last = focusables[focusables.length - 1];
        if (e.shiftKey && document.activeElement === first) {
          e.preventDefault();
          last.focus();
        } else if (!e.shiftKey && document.activeElement === last) {
          e.preventDefault();
          first.focus();
        }
      }
    };
    window.addEventListener('keydown', onKey);
    return () => {
      document.body.style.overflow = '';
      window.removeEventListener('keydown', onKey);
      previous?.focus();
    };
  }, [open, close]);

  if (!open) return null;

  const bullets = [
    `Every plan is 30% off — from $${ENTRY_PRICE}`,
    `${EXTENSIONS.length + MODULES.length} conversion features & Divi modules, all included`,
    'Use it on 1 site up to Unlimited websites',
    `${DATA.pricing.guaranteeDays}-day money-back guarantee`,
  ];

  return (
    <div className="fixed inset-0 z-[80] flex items-center justify-center p-4 sm:p-6">
      <div aria-hidden="true" className="animate-fade absolute inset-0 bg-ink/60 backdrop-blur-sm" />
      <div
        ref={dialogRef}
        role="dialog"
        aria-modal="true"
        aria-labelledby="exit-popup-title"
        tabIndex={-1}
        className="animate-popup-in relative max-h-[90dvh] w-full max-w-3xl overflow-y-auto rounded-xl3 bg-white shadow-lift outline-none"
      >
        <button
          onClick={close}
          aria-label="Close offer"
          className="absolute right-3 top-3 z-10 rounded-lg bg-white/10 p-2 text-white/80 transition-colors hover:bg-white/20 hover:text-white sm:bg-transparent sm:text-ink-muted sm:hover:bg-brand-50 sm:hover:text-brand"
        >
          <X className="h-4 w-4" aria-hidden="true" />
        </button>
        <div className="grid sm:grid-cols-[minmax(0,1fr)_minmax(0,1.3fr)]">
          <div className="relative flex flex-col overflow-hidden bg-gradient-to-br from-brand-950 via-brand-800 to-brand-950 p-6 sm:p-8">
            <span
              aria-hidden="true"
              className="animate-sheen pointer-events-none absolute inset-0 bg-[linear-gradient(110deg,transparent_35%,rgba(255,255,255,0.1)_50%,transparent_65%)] bg-[length:200%_100%]"
            />
            <div className="relative flex-1 py-2">
              <span className="sr-only">30% off</span>
              <PixelText text="30%" className="w-full drop-shadow-[0_0_18px_rgba(118,131,242,0.4)]" />
            </div>
            <div className="relative mt-8">
              <Countdown endsAt={t.endsAt} />
            </div>
          </div>
          <div className="flex flex-col p-6 sm:p-8">
            <span className="eyebrow self-start">
              <Sparkles className="h-3 w-3" aria-hidden="true" />
              Cyber Monday
            </span>
            <h2 id="exit-popup-title" className="mt-4 text-display-md sm:text-display-lg">
              Don&apos;t miss the <span className="bg-brand-gradient bg-clip-text text-transparent">year-end sale</span>
            </h2>
            <ul className="mt-6 space-y-2.5 text-sm font-medium">
              {bullets.map((b) => (
                <li key={b} className="flex gap-2.5">
                  <Check className="mt-0.5 h-4 w-4 shrink-0 text-success" aria-hidden="true" />
                  {b}
                </li>
              ))}
            </ul>
            <div className="mt-8 flex flex-col items-start gap-3">
              <Button href={DATA.promo.ctaHref} size="lg" className="w-full sm:w-auto">
                Grab the deal now
                <ArrowRight className="h-4 w-4" aria-hidden="true" />
              </Button>
              <p className="text-xs text-ink-muted">No code needed · discount applied automatically at checkout</p>
              <button onClick={close} className="text-xs font-medium text-ink-muted underline-offset-2 hover:text-ink-soft hover:underline">
                No thanks
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
