import Link from 'next/link';
import { ArrowRight } from 'lucide-react';
import { Reveal } from '@/components/motion/Reveal';
import { CountUp } from '@/components/motion/CountUp';
import { MotionMedia } from '@/components/motion/MotionMedia';
import { Head } from '@/components/ui/Head';
import { Button } from '@/components/ui/Button';
import { JsonLd } from '@/components/ui/JsonLd';
import { ShowcaseTabs } from '@/components/sections/ShowcaseTabs';
import { Testimonials } from '@/components/sections/Testimonials';
import { EXTENSIONS, MODULES } from '@/lib/content';
import { SITE } from '@/lib/site';
import { PriceComparison } from '@/components/sections/PriceComparison';

export const metadata = { title: { absolute: 'DiviMise: Woo Toolbox for Divi WooCommerce Stores' }, description: SITE.description, alternates: { canonical: '/' } };

/** Section order follows research: Hero → Proof → Showcase → Benefits/Features → Modules → Reviews → single CTA. */
export default function Home() {
  return (
    <>
      <JsonLd />
      <section className="relative overflow-hidden bg-hero-radial pb-20 pt-32 md:pt-40">
        <div className="container grid items-center gap-12 lg:grid-cols-[1.05fr_1fr]">
          <Reveal>
            <span className="eyebrow">Woo Toolbox · For Divi + WooCommerce</span>
            <h1 className="mt-5 text-display-xl">Make every Divi product page <span className="bg-brand-gradient bg-clip-text text-transparent">sell harder</span></h1>
            <p className="mt-5 max-w-xl text-lg text-ink-soft">Add Buy Now, swatches, stock urgency, price-drop alerts and more to your Divi store. Switch each feature on with a single toggle.</p>
            <div className="mt-8 flex flex-wrap items-center gap-5"><Button href="/woo-toolbox" size="lg">Get Woo Toolbox</Button><Link href="/extensions" className="group inline-flex items-center gap-1 font-semibold text-brand">See every feature <ArrowRight className="h-4 w-4 transition group-hover:translate-x-1" aria-hidden="true" /></Link></div>
          </Reveal>
          <Reveal delay={0.12}><MotionMedia slug="hero-scene" ratio="960/612" priority className="shadow-lift" /></Reveal>
        </div>
      </section>
      <section aria-label="At a glance" className="border-y border-surface-line bg-surface-alt py-8">
        <div className="container grid grid-cols-2 gap-6 text-center md:grid-cols-4">
          {[[<CountUp key="a" value={11} />, 'Conversion extensions'], [<CountUp key="b" value={2} />, 'Visual Divi modules'], ['Divi', 'Builder-native'], ['WooCommerce', 'Native']].map(([v, l], i) => <div key={i}><p className="font-display text-3xl font-bold text-brand">{v}</p><p className="text-sm text-ink-soft">{l as string}</p></div>)}
        </div>
      </section>
      <section className="section"><div className="container"><Head eyebrow="See it work" title="Watch each feature do its job" sub="Real storefront interactions — click by click." /><ShowcaseTabs /></div></section>
      <section className="section bg-surface-alt"><div className="container">
        <Head eyebrow="11 extensions" title="Every nudge a shopper needs, nothing they don’t" sub="Enable only what you use — each feature has its own on/off switch and settings." />
        <ul className="mt-12 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">{EXTENSIONS.map((e, i) => (
          <li key={e.slug}><Reveal delay={(i % 3) * 0.06} className="h-full"><Link href={`/extensions#${e.slug}`} className="card card-hover group flex h-full gap-4 p-5"><span className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-brand-50 text-brand transition group-hover:bg-brand group-hover:text-white"><e.icon className="h-5 w-5" aria-hidden="true" /></span><span><h3 className="font-semibold">{e.name}</h3><p className="mt-1 text-sm text-ink-soft">{e.blurb}</p></span></Link></Reveal></li>))}</ul>
      </div></section>
      <PriceComparison />
      <section className="section"><div className="container">
        <Head eyebrow="2 modules" title="Design your product listings visually" />
        <div className="mt-12 grid gap-8 md:grid-cols-2">{MODULES.map((m) => <Reveal key={m.slug}><MotionMedia slug={m.slug} ratio={m.slug === 'product-grid' ? '1374/595' : '1286/577'} /><h3 className="mt-4 text-xl font-semibold">{m.name}</h3><p className="text-ink-soft">{m.blurb}</p></Reveal>)}</div>
        <div className="mt-10 text-center"><Button href="/modules" variant="secondary">Explore modules</Button></div>
      </div></section>
      <Testimonials />
      <section className="section pt-0"><div className="container"><div className="rounded-xl3 bg-brand-gradient p-10 text-center text-white md:p-16"><h2 className="mx-auto max-w-2xl font-display text-display-md !text-white">Give your Divi store the features that convert</h2><Button href="/woo-toolbox" variant="light" size="lg" className="mt-8">Get Woo Toolbox</Button></div></div></section>
    </>
  );
}
