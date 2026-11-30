import Image from 'next/image';
import Link from 'next/link';
import { ArrowUp, ArrowUpRight, Layers, ShieldCheck, Sparkles, type LucideIcon } from 'lucide-react';
import { Button } from '@/components/ui/Button';
import { DATA, ENTRY_PRICE } from '@/lib/data';

const F = DATA.footer;
const ICONS: Record<string, LucideIcon> = { ShieldCheck, Layers, Sparkles };
const isExternal = (href: string) => /^https?:\/\//.test(href);
type FooterLink = { label: string; href: string; note?: string; badge?: string };

/**
 * DEV NOTES
 * - Content comes from data.json → footer (intro, badges, socials, columns, copyright). Add/remove links there.
 * - Layout: 1 col (mobile) → 2 cols (sm, intro spans both) → 4 cols (lg: 1.6fr 1fr 1fr 1fr).
 * - Decoration (aria-hidden): two blurred brand glows, a masked dot texture and an outlined wordmark that bleeds off the bottom edge.
 * - Links: underline slides in on hover (after: pseudo-element, 200ms); external links open in a new tab with an ↗ icon and a screen-reader hint.
 * - Legal page links (Privacy / Refund / Terms) live in data.json → footer.columns; they point to /privacy-policy, /privacy-policy#refund-policy and /terms.
 */
function FooterAnchor({ l, className }: { l: FooterLink; className: string }) {
  const ext = isExternal(l.href);
  const inner = <>{l.label}{ext && <><ArrowUpRight className="h-3.5 w-3.5 opacity-60" aria-hidden="true" /><span className="sr-only"> (opens in a new tab)</span></>}</>;
  return ext
    ? <a href={l.href} target="_blank" rel="noopener noreferrer" className={className}>{inner}</a>
    : <Link href={l.href} className={className}>{inner}</Link>;
}
const linkCls = "relative inline-flex items-center gap-1.5 py-1 text-[15px] text-white/70 transition-colors duration-200 hover:text-white after:absolute after:-bottom-0.5 after:left-0 after:h-px after:w-0 after:bg-brand-300 after:transition-all after:duration-200 hover:after:w-full focus-visible:text-white";

export function Footer() {
  return (
    <footer className="relative overflow-hidden bg-brand-950 text-white/70">
      <div aria-hidden="true" className="pointer-events-none absolute -left-32 -top-32 h-96 w-96 rounded-full bg-brand-600/30 blur-3xl" />
      <div aria-hidden="true" className="pointer-events-none absolute -right-24 top-1/3 h-80 w-80 rounded-full bg-brand-400/10 blur-3xl" />
      <div aria-hidden="true" className="pointer-events-none absolute inset-0" style={{ backgroundImage: 'radial-gradient(rgba(255,255,255,.07) 1px, transparent 1px)', backgroundSize: '24px 24px', WebkitMaskImage: 'linear-gradient(to bottom, #000, transparent 65%)', maskImage: 'linear-gradient(to bottom, #000, transparent 65%)' }} />

      <div className="container relative">
        <div className="grid grid-cols-1 gap-12 pb-14 pt-16 sm:grid-cols-2 md:pt-20 lg:grid-cols-[minmax(0,1.6fr)_minmax(0,1fr)_minmax(0,1fr)_minmax(0,1fr)] lg:gap-10">
          <div className="sm:col-span-2 lg:col-span-1">
            <Link href="/" aria-label="DiviMise home" className="inline-block"><Image src="/images/brand/logo-light.png" alt="DiviMise" width={160} height={29} /></Link>
            <p className="mt-5 max-w-sm text-[15px] leading-relaxed text-white/65">{F.intro}</p>
            <ul className="mt-6 flex flex-wrap gap-2">
              {F.badges.map((b) => { const I = ICONS[b.icon]; return <li key={b.text} className="inline-flex items-center gap-1.5 rounded-full border border-white/10 bg-white/[0.04] px-3 py-1.5 text-xs font-medium text-white/80">{I && <I className="h-3.5 w-3.5 text-brand-300" aria-hidden="true" />}{b.text}</li>; })}
            </ul>
            <div className="mt-7 flex flex-wrap items-center gap-4">
              <Button href={F.ctaHref} variant="light">{F.ctaLabel} · ${ENTRY_PRICE}</Button>
              {F.socials.length > 0 && <ul className="flex gap-2" aria-label="Social links">{(F.socials as { label: string; href: string }[]).map((s) => <li key={s.label}><a href={s.href} target="_blank" rel="noopener noreferrer" className="flex h-10 w-10 items-center justify-center rounded-full border border-white/15 text-xs font-semibold text-white/80 transition hover:border-white/40 hover:text-white">{s.label.slice(0, 2)}<span className="sr-only">{s.label}</span></a></li>)}</ul>}
            </div>
          </div>

          {F.columns.map((col) => (
            <nav key={col.title} aria-labelledby={`footer-${col.title}`}>
              <h2 id={`footer-${col.title}`} className="flex items-center gap-2 font-display text-xs font-semibold uppercase tracking-[0.14em] text-white"><span aria-hidden="true" className="h-px w-5 bg-brand-400" />{col.title}</h2>
              {'style' in col && col.style === 'cards' ? (
                <ul className="mt-5 space-y-3">{(col.links as FooterLink[]).map((l) => (
                  <li key={l.href}><Link href={l.href} className="group block rounded-xl border border-white/10 bg-white/[0.03] p-3.5 transition duration-200 hover:-translate-y-0.5 hover:border-brand-400/50 hover:bg-white/[0.07]">
                    <span className="flex items-center justify-between gap-2 text-[15px] font-semibold text-white">{l.label}<span className="flex items-center gap-2">{l.badge && <span className="rounded-full bg-success px-2 py-0.5 text-[10px] font-bold uppercase tracking-wide text-white">{l.badge}</span>}<ArrowUpRight className="h-4 w-4 text-white/40 transition group-hover:text-white" aria-hidden="true" /></span></span>
                    {l.note && <span className="mt-1 block text-xs text-white/55">{l.note}</span>}
                  </Link></li>))}</ul>
              ) : (
                <ul className="mt-5 space-y-1.5">{(col.links as FooterLink[]).map((l) => <li key={l.label}><FooterAnchor l={l} className={linkCls} /></li>)}</ul>
              )}
            </nav>
          ))}
        </div>

        <div className="flex flex-col items-center justify-between gap-4 border-t border-white/10 py-6 text-xs text-white/55 sm:flex-row">
          <p>© {new Date().getFullYear()} DiviMise. {F.copyright}</p>
          <p className="order-last sm:order-none">{F.tagline}</p>
          <a href="#" className="group inline-flex items-center gap-2 rounded-full border border-white/15 px-4 py-2 font-semibold text-white/80 transition hover:border-white/40 hover:text-white">Back to top<ArrowUp className="h-3.5 w-3.5 transition group-hover:-translate-y-0.5" aria-hidden="true" /></a>
        </div>
      </div>

      <div aria-hidden="true" className="pointer-events-none relative -mb-[0.17em] select-none text-center font-display font-bold leading-[0.8] tracking-tighter text-transparent" style={{ fontSize: 'clamp(5rem, 21vw, 19rem)', WebkitTextStroke: '1.5px rgba(255,255,255,.08)' }}>DiviMise</div>
    </footer>
  );
}
