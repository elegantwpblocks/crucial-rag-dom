'use client';
import Link from 'next/link';
import { useCallback, useEffect, useState } from 'react';
import { ArrowRight, Sparkles, X } from 'lucide-react';
import { DATA } from '@/lib/data';
import { cn } from '@/lib/cn';
import { useCountdown } from './useCountdown';

/**
 * SaleTopBar — dismissible, animated promo bar pinned above the Header.
 * Renders nothing on the server, then drops in after mount if the visitor
 * hasn't dismissed this sale (persisted per sale id in localStorage).
 * While visible it sets `--topbar-h` on <html> so the fixed Header offsets itself.
 */

const pad = (n: number) => String(n).padStart(2, '0');

function Unit({ value, suffix }: { value: string; suffix?: string }) {
  return (
    <span key={value} className="animate-tick inline-block">
      {value}
      {suffix && <span className="ml-px text-white/60">{suffix}</span>}
    </span>
  );
}

export function SaleTopBar() {
  const t = DATA.promo.topbar;
  const [mounted, setMounted] = useState(false);
  const [open, setOpen] = useState(false);
  const [closing, setClosing] = useState(false);
  const { days, hours, minutes, seconds, expired } = useCountdown(t.endsAt);

  const close = useCallback(() => {
    setClosing(true);
    document.documentElement.style.setProperty('--topbar-h', '0px');
    window.setTimeout(() => setOpen(false), 350);
  }, []);

  useEffect(() => {
    setMounted(true);
    const dismissed = localStorage.getItem(`divimise:topbar-dismissed:${t.id}`);
    const past = new Date(t.endsAt).getTime() < Date.now();
    if (dismissed || past) return;
    setOpen(true);
    document.documentElement.style.setProperty('--topbar-h', '40px');
    return () => document.documentElement.style.setProperty('--topbar-h', '0px');
  }, [t.id, t.endsAt]);

  useEffect(() => {
    if (expired && open) close();
  }, [expired, open, close]);

  if (!mounted || !open) return null;

  return (
    <div
      role="region"
      aria-label="Cyber Monday offer"
      className={cn(
        'fixed inset-x-0 top-0 z-[60] transition-all duration-300 ease-out-expo',
        closing ? '-translate-y-full opacity-0' : 'animate-topbar-in',
      )}
    >
      <div className="relative overflow-hidden bg-gradient-to-r from-brand-950 via-brand-800 to-brand-950 text-white">
        <span
          aria-hidden="true"
          className="animate-sheen pointer-events-none absolute inset-0 bg-[linear-gradient(110deg,transparent_35%,rgba(255,255,255,0.14)_50%,transparent_65%)] bg-[length:200%_100%]"
        />
        <div className="container relative flex h-10 items-center justify-center gap-2 text-xs sm:text-[13px]">
          <Link href="/pricing" className="flex min-w-0 items-center gap-2 rounded-md">
            <Sparkles className="h-3.5 w-3.5 shrink-0 text-brand-300" aria-hidden="true" />
            <span className="truncate font-medium text-white/90">
              <span className="hidden font-semibold text-white sm:inline">Cyber Monday · </span>
              <b className="font-semibold text-white">30% off Woo Toolbox</b>
              <span className="hidden md:inline"> — auto-applied at checkout, no code needed</span>
            </span>
          </Link>
          <span
            role="timer"
            aria-label={`Offer ends in ${days} days ${hours} hours ${minutes} minutes`}
            className="inline-flex shrink-0 items-center gap-0.5 rounded-full bg-white/10 px-2.5 py-1 font-mono text-[11px] tabular-nums text-white"
          >
            <Unit value={pad(days)} suffix="d" />
            <span className="text-white/50"> </span>
            <Unit value={pad(hours)} />
            <span className="text-white/50">:</span>
            <Unit value={pad(minutes)} />
            <span className="text-white/50">:</span>
            <Unit value={pad(seconds)} />
          </span>
          <Link
            href="/pricing"
            className="group hidden shrink-0 items-center gap-1 rounded-full bg-white px-3 py-1 text-xs font-semibold text-brand-950 transition-colors hover:bg-brand-100 md:inline-flex"
          >
            {t.ctaLabel}
            <ArrowRight className="h-3 w-3 transition-transform group-hover:translate-x-0.5" aria-hidden="true" />
          </Link>
          <button onClick={close} aria-label="Dismiss offer" className="shrink-0 rounded-md p-1.5 text-white/70 transition-colors hover:text-white">
            <X className="h-4 w-4" aria-hidden="true" />
          </button>
        </div>
      </div>
    </div>
  );
}
