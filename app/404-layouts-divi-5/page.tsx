import Link from 'next/link';
import { ArrowRight, Download, Link2, MessageSquare, MousePointerClick, Search, ShieldCheck, Sparkles, type LucideIcon } from 'lucide-react';
import { Head } from '@/components/ui/Head';
import { Faq } from '@/components/ui/Faq';
import { JsonLd } from '@/components/ui/JsonLd';
import { Button } from '@/components/ui/Button';
import { Reveal } from '@/components/motion/Reveal';
import { MotionMedia } from '@/components/motion/MotionMedia';
import { CtaBand } from '@/components/sections/CtaBand';
import { DATA, ENTRY_PRICE } from '@/lib/data';
import type { MotionSlug } from '@/lib/media';

const L = DATA.layouts404;
const ICONS: Record<string, LucideIcon> = { MessageSquare, Search, Link2, MousePointerClick, Sparkles, ShieldCheck };
export const metadata = { title: '404 Free Layouts for Divi 5', description: 'Free, animated 404 page layouts for Divi 5: clear message, search box, helpful links and a call to action that keep visitors on your site.', alternates: { canonical: '/404-layouts-divi-5' } };

/** The download button is driven by data.json → layouts404.downloadUrl. While it is empty the page shows a "get notified" action instead of a dead link. */
function DownloadButton({ size = 'lg' as 'md' | 'lg' }) {
  return L.downloadUrl
    ? <Button href={L.downloadUrl} size={size} external><Download className="h-5 w-5" aria-hidden="true" />{L.downloadLabel}</Button>
    : <Button href={L.comingSoonHref} size={size}>{L.comingSoonLabel}</Button>;
}
/**
 * Page flow (research: 404 best practices): hero → the animated layout → why a 404 matters (sourced stat) → anatomy of a good 404
 * → how to use in Divi 5 → FAQ → cross-sell Woo Toolbox. Layout list is data-driven, so adding more layouts = adding items in data.json.
 */
export default function Page() {
  const item = L.items[0];
  return (
    <>
      <JsonLd name="404 Free Layouts for Divi 5" description={L.sub} price="0" />
      <section className="relative overflow-hidden bg-hero-radial pb-16 pt-32 md:pt-40"><div className="container grid grid-cols-1 items-center gap-12 lg:grid-cols-[minmax(0,1fr)_minmax(0,1.1fr)]">
        <Reveal>
          <span className="eyebrow">{L.eyebrow}</span>
          <h1 className="mt-5 text-display-xl">{L.title}</h1>
          <p className="mt-5 max-w-xl text-lg text-ink-soft">{L.sub}</p>
          <div className="mt-8 flex flex-wrap items-center gap-5"><DownloadButton /><Link href="#how" className="group inline-flex items-center gap-1 font-semibold text-brand">How to use it <ArrowRight className="h-4 w-4 transition group-hover:translate-x-1" aria-hidden="true" /></Link></div>
        </Reveal>
        <Reveal delay={0.1}><MotionMedia slug={item.motion as MotionSlug} ratio="960/612" className="shadow-lift" /></Reveal>
      </div></section>

      <section className="section" aria-labelledby="layout-h"><div className="container">
        <Head eyebrow="The layout" title={item.name} sub={item.blurb} />
        <ul className="mt-6 flex flex-wrap justify-center gap-2">{item.tags.map((t) => <li key={t} className="rounded-full bg-brand-50 px-3 py-1 text-sm font-semibold text-brand">{t}</li>)}</ul>
        <h2 id="layout-h" className="sr-only">Layout preview</h2>
      </div></section>

      <section className="border-y border-surface-line bg-surface-alt py-14"><div className="container"><Reveal className="mx-auto max-w-3xl text-center">
        <p className="font-display text-6xl font-bold text-brand">{L.stat.value}</p><p className="mt-3 text-lg">{L.stat.label}</p>
        <a href={L.stat.url} target="_blank" rel="noopener noreferrer nofollow" className="mt-3 inline-block text-xs text-ink-muted underline-offset-2 hover:text-brand hover:underline">Source: {L.stat.source}</a>
        <p className="mt-6 text-ink-soft">A good 404 page is cheap insurance: it helps visitors recover and keeps them in your funnel.</p>
      </Reveal></div></section>

      <section className="section"><div className="container">
        <Head eyebrow="What's inside" title="Everything a good 404 page needs" sub="Based on common 404 best practices: be clear, be helpful, stay on brand." />
        <ul className="mt-12 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">{L.anatomy.map((a, i) => { const I = ICONS[a.icon]; return (
          <li key={a.title}><Reveal delay={(i % 3) * 0.06} className="h-full"><div className="card card-hover h-full p-6"><span className="flex h-11 w-11 items-center justify-center rounded-xl bg-brand-50 text-brand">{I && <I className="h-5 w-5" aria-hidden="true" />}</span><h3 className="mt-4 text-lg font-semibold">{a.title}</h3><p className="mt-2 text-sm text-ink-soft">{a.text}</p></div></Reveal></li>); })}</ul>
      </div></section>

      <section id="how" className="section scroll-mt-20 bg-surface-alt"><div className="container">
        <Head eyebrow="How to use it" title="From download to live in four steps" />
        <ol className="mx-auto mt-12 grid max-w-4xl gap-6 sm:grid-cols-2">{L.steps.map((s, i) => (
          <li key={s.title}><Reveal delay={i * 0.06} className="h-full"><div className="card flex h-full gap-4 p-6"><span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-full bg-brand font-display font-bold text-white">{i + 1}</span><div><h3 className="font-semibold">{s.title}</h3><p className="mt-1 text-sm text-ink-soft">{s.text}</p></div></div></Reveal></li>))}</ol>
        <div className="mt-10 text-center"><DownloadButton /></div>
      </div></section>

      <section className="section"><div className="container"><Head eyebrow="FAQ" title="Questions about the 404 layouts" /><Faq items={L.faq as [string, string][]} /></div></section>
      <CtaBand title="Selling with Divi and WooCommerce?" href="/woo-toolbox" label={`Explore Woo Toolbox from $${ENTRY_PRICE}`} />
    </>
  );
}
