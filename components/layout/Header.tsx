'use client';
import Image from 'next/image';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useEffect, useState } from 'react';
import { Menu, X } from 'lucide-react';
import { NAV } from '@/lib/site';
import { ENTRY_PRICE } from '@/lib/data';
import { Button } from '@/components/ui/Button';
import { cn } from '@/lib/cn';

/**
 * DEV NOTES
 * - Sticky, transparent at scrollY<8; after that: white/80 + backdrop-blur + 1px border (200ms).
 * - Active link: brand-600 text with 2px underline bar.
 * - Mobile (<lg): full-height sheet, aria-expanded on toggle, Esc closes, body scroll locked.
 */
export function Header() {
  const [scrolled, setScrolled] = useState(false);
  const [open, setOpen] = useState(false);
  const path = usePathname();

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 8);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    return () => window.removeEventListener('scroll', onScroll);
  }, []);
  useEffect(() => setOpen(false), [path]);
  useEffect(() => {
    document.body.style.overflow = open ? 'hidden' : '';
    const esc = (e: KeyboardEvent) => e.key === 'Escape' && setOpen(false);
    window.addEventListener('keydown', esc);
    return () => window.removeEventListener('keydown', esc);
  }, [open]);

  return (
    <header className={cn('fixed inset-x-0 top-[var(--topbar-h,0px)] z-50 transition-all duration-200', scrolled || open ? 'border-b border-surface-line bg-white/80 backdrop-blur-xl' : 'bg-transparent')}>
      <div className="container flex h-16 items-center justify-between">
        <Link href="/" aria-label="DiviMise home"><Image src="/images/brand/logo.png" alt="DiviMise" width={130} height={23} priority /></Link>
        <nav aria-label="Primary" className="hidden items-center gap-1 lg:flex">
          {NAV.map((n) => {
            const active = n.href === '/' ? path === '/' : path.startsWith(n.href);
            return (
              <Link key={n.href} href={n.href} aria-current={active ? 'page' : undefined}
                className={cn('relative rounded-lg px-3 py-2 text-sm font-medium transition-colors', active ? 'text-brand' : 'text-ink-soft hover:text-brand')}>
                {n.label}
                {active && <span className="absolute inset-x-3 -bottom-0.5 h-0.5 rounded bg-brand" />}
              </Link>
            );
          })}
        </nav>
        <div className="hidden lg:block"><Button href="/pricing">Grab Now at ${ENTRY_PRICE}</Button></div>
        <button className="rounded-lg p-2 lg:hidden" aria-label={open ? 'Close menu' : 'Open menu'} aria-expanded={open} aria-controls="mobile-nav" onClick={() => setOpen(!open)}>
          {open ? <X /> : <Menu />}
        </button>
      </div>
      {open && (
        <nav id="mobile-nav" aria-label="Mobile" className="container flex h-[calc(100dvh-4rem-var(--topbar-h,0px))] flex-col gap-1 pt-4 lg:hidden">
          {NAV.map((n) => <Link key={n.href} href={n.href} className="rounded-xl px-3 py-3 font-display text-xl font-semibold hover:bg-brand-50">{n.label}</Link>)}
          <Button href="/pricing" size="lg" className="mt-4">Grab Now at ${ENTRY_PRICE}</Button>
        </nav>
      )}
    </header>
  );
}
