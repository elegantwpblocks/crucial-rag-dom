import Image from 'next/image';
import Link from 'next/link';
import { ArrowRight, Check, ShieldCheck } from 'lucide-react';
import { Head } from '@/components/ui/Head';
import { Faq } from '@/components/ui/Faq';
import { JsonLd } from '@/components/ui/JsonLd';
import { Button } from '@/components/ui/Button';
import { Reveal } from '@/components/motion/Reveal';
import { MotionMedia } from '@/components/motion/MotionMedia';
import { PromoBanner } from '@/components/sections/PromoBanner';
import { PricingPlans } from '@/components/sections/PricingPlans';
import { PriceComparison } from '@/components/sections/PriceComparison';
import { RoiCalculator } from '@/components/sections/RoiCalculator';
import { StickyBuyBar } from '@/components/sections/StickyBuyBar';
import { CtaBand } from '@/components/sections/CtaBand';
import { CATS, EXTENSIONS, MODULES } from '@/lib/content';
import { DATA, ENTRY_PRICE, PLANS } from '@/lib/data';

const W = DATA.wooToolbox;
export const metadata = {
  title: 'Woo Toolbox: 11 WooCommerce Conversion Features for Divi',
  description: `Add Buy Now, variation swatches, stock and price-drop alerts, live visitors, free-shipping goal and more to Divi. From $${ENTRY_PRICE}, ${DATA.pricing.guaranteeDays}-day money-back guarantee.`,
  alternates: { canonical: '/woo-toolbox' },
};
/**
 * Page flow (from research): Hero → Problem proof (sourced stats) → Feature deep-dive grouped by outcome → Modules → ROI calculator →
 * Price comparison → Who it's for → Plans (+promo) → FAQ → single CTA. Sticky buy bar appears after the hero and hides at #pricing.
 */
export default function Page() {
  const high = Math.max(...PLANS.map((p) => p.price));
  return (
    <>
      <JsonLd name="Woo Toolbox" price={String(ENTRY_PRICE)} high={String(high)} count={PLANS.length} />
      <section className="relative overflow-hidden bg-hero-radial pb-16 pt-32 md:pt-40"><div className="container grid items-center gap-12 lg:grid-cols-2">
        <Reveal>
          <span className="eyebrow">{W.hero.eyebrow}</span>
          <h1 className="mt-5 text-display-xl">10+ Extensions <br/> Divi 5 Modules <span className="bg-brand-gradient bg-clip-text text-transparent">One Plugin</span></h1>
          <p className="mt-5 max-w-xl text-lg text-ink-soft">{W.hero.sub}</p>
          <ul className="mt-6 space-y-2 text-sm font-medium">{W.hero.bullets.map((b) => <li key={b} className="flex gap-2"><Check className="h-5 w-5 shrink-0 text-success" aria-hidden="true" />{b}</li>)}</ul>
          <div className="mt-8 flex flex-wrap items-center gap-5"><Button href="#pricing" size="lg">Get Woo Toolbox for ${ENTRY_PRICE}</Button><Link href="#features" className="group inline-flex items-center gap-1 font-semibold text-brand">See all 11 features <ArrowRight className="h-4 w-4 transition group-hover:translate-x-1" aria-hidden="true" /></Link></div>
          {DATA.promo.enabled && <p className="mt-4 text-sm text-ink-soft">{DATA.promo.label}: use code <b className="rounded bg-white px-1.5 py-0.5 font-mono text-brand">{DATA.promo.code}</b></p>}
        </Reveal>
        <Reveal delay={0.1}><Image src="/images/products/woo-toolbox-featured-image-1426x796.jpg" alt="Woo Toolbox features inside a Divi WooCommerce store" width={1426} height={796} priority className="rounded-xl3 shadow-lift" /></Reveal>
      </div></section>

      <section className="border-y border-surface-line bg-surface-alt py-14" aria-labelledby="problem-h"><div className="container">
        <h2 id="problem-h" className="mx-auto max-w-2xl text-center text-display-md">{W.problem.title}</h2>
        <ul className="mx-auto mt-10 grid max-w-4xl gap-6 sm:grid-cols-2">{W.problem.stats.map((s) => (
          <li key={s.value}><Reveal className="h-full"><div className="card h-full p-8 text-center"><p className="font-display text-5xl font-bold text-brand">{s.value}</p><p className="mt-2 font-medium">{s.label}</p><a href={s.url} target="_blank" rel="noopener noreferrer nofollow" className="mt-3 inline-block text-xs text-ink-muted underline-offset-2 hover:text-brand hover:underline">Source: {s.source}</a></div></Reveal></li>))}</ul>
        <p className="mt-8 text-center text-ink-soft">Woo Toolbox targets exactly these moments: friction at checkout, hidden costs and hesitation.</p>
      </div></section>

      <section id="features" className="section scroll-mt-20"><div className="container">
        <Head eyebrow="11 features" title="Everything that turns visitors into customers" sub="Each feature has its own toggle and settings, so you only load what you use." />
        {CATS.map((cat) => (
          <div key={cat} className="mt-20">
            <h3 className="text-center font-display text-sm font-semibold uppercase tracking-wider text-brand">{cat}</h3>
            <div className="mt-8 space-y-16">{EXTENSIONS.filter((e) => e.cat === cat).map((e) => { const doc = (W.featureDocs as Record<string, string>)[e.slug]; const i = EXTENSIONS.indexOf(e); return (
              <div key={e.slug} id={e.slug} className="grid scroll-mt-24 items-center gap-8 lg:grid-cols-2 lg:gap-14">
                <Reveal className={i % 2 ? 'lg:order-2' : ''}><span className="flex h-12 w-12 items-center justify-center rounded-xl bg-brand-50 text-brand"><e.icon className="h-6 w-6" aria-hidden="true" /></span><h4 className="mt-4 text-display-md">{e.name}</h4><p className="mt-3 text-lg text-ink-soft">{e.blurb}</p>{doc && <Link href={`/docs/extension/${doc}`} className="group mt-5 inline-flex items-center gap-1 font-semibold text-brand">Read the setup guide <ArrowRight className="h-4 w-4 transition group-hover:translate-x-1" aria-hidden="true" /></Link>}</Reveal>
                <Reveal delay={0.08}>{e.motion && <MotionMedia slug={e.motion} />}</Reveal>
              </div>); })}</div>
          </div>))}
      </div></section>

      <section className="section bg-surface-alt"><div className="container">
        <Head eyebrow="2 Divi modules" title="Product modules built for the Divi Builder" sub="Design your product listings visually, then style every card element." />
        <div className="mt-12 grid gap-8 md:grid-cols-2">{MODULES.map((m) => <Reveal key={m.slug}><MotionMedia slug={m.slug} ratio={m.slug === 'product-grid' ? '960/600' : '960/600'} /><h3 className="mt-4 text-xl font-semibold">{m.name}</h3><p className="text-ink-soft">{m.blurb}</p><Link href={`/docs/module/${m.slug}`} className="mt-2 inline-block text-sm font-semibold text-brand hover:underline">Read the guide →</Link></Reveal>)}</div>
      </div></section>

      <section id="calculator" className="section scroll-mt-20"><div className="container"><Head eyebrow="ROI calculator" title={W.roi.title} sub={W.roi.sub} /><div className="mt-12"><RoiCalculator /></div></div></section>

      <PriceComparison />

      <section className="section bg-surface-alt"><div className="container">
        <Head eyebrow="Who it's for" title="One plugin, three ways to use it" />
        <ul className="mt-12 grid gap-6 md:grid-cols-3">{W.useCases.map((u) => { const p = PLANS.find((x) => x.id === u.plan)!; return <li key={u.plan}><Reveal className="h-full"><div className="card h-full p-6"><p className="text-xs font-semibold uppercase tracking-wide text-brand">{p.name} plan · ${p.price}</p><h3 className="mt-2 text-xl font-semibold">{u.who}</h3><p className="mt-2 text-ink-soft">{u.text}</p></div></Reveal></li>; })}</ul>
      </div></section>

      <section id="pricing" className="section scroll-mt-20"><div className="container">
        <PromoBanner />
        <Head eyebrow={DATA.pricing.eyebrow} title={DATA.pricing.title} sub={DATA.pricing.sub} />
        <div className="mt-14"><PricingPlans /></div>
        <p className="mt-8 flex items-center justify-center gap-2 text-sm text-ink-soft"><ShieldCheck className="h-4 w-4 text-success" aria-hidden="true" />Full refund within {DATA.pricing.guaranteeDays} days of purchase if Woo Toolbox isn't right for your store.</p>
      </div></section>

      <section className="section pt-0"><div className="container"><Head eyebrow="FAQ" title="Before you buy" /><Faq items={DATA.contact.faq as [string, string][]} /></div></section>
      <CtaBand title="Grab Today" href="#pricing" label={`Get Woo Toolbox for $${ENTRY_PRICE}`} />
      <StickyBuyBar />
    </>
  );
}
