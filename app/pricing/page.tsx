import { Smartphone, SlidersHorizontal, LifeBuoy, RefreshCw, type LucideIcon } from 'lucide-react';
import { Head } from '@/components/ui/Head';
import { Faq } from '@/components/ui/Faq';
import { JsonLd } from '@/components/ui/JsonLd';
import { PromoBanner } from '@/components/sections/PromoBanner';
import { PricingPlans } from '@/components/sections/PricingPlans';
import { PriceComparison } from '@/components/sections/PriceComparison';
import { CtaBand } from '@/components/sections/CtaBand';
import { DATA, ENTRY_PRICE } from '@/lib/data';
const ICONS: Record<string, LucideIcon> = { Smartphone, SlidersHorizontal, LifeBuoy, RefreshCw };
const P = DATA.pricing;
export const metadata = { title: 'Woo Toolbox Plan: Pricing for Every Divi Store', description: `Woo Toolbox pricing: every feature on every plan, 1 site, unlimited sites, or lifetime. ${P.guaranteeDays}-day money-back guarantee.`, alternates: { canonical: '/pricing' } };
export default function Page() {
  return (
    <>
      <JsonLd name="Woo Toolbox" price={String(ENTRY_PRICE)} />
      <section className="section bg-hero-radial pt-32 md:pt-40"><div className="container">
        {/* <PromoBanner /> */}
        <Head h1 eyebrow={P.eyebrow} title={P.title} sub={P.sub} />
        <div className="mt-14"><PricingPlans /></div>
        <ul className="mt-20 grid gap-6 sm:grid-cols-2 lg:grid-cols-4">{P.includes.map((x) => { const I = ICONS[x.icon]; return <li key={x.title} className="card p-6"><span className="flex h-10 w-10 items-center justify-center rounded-xl bg-brand-50 text-brand">{I && <I className="h-5 w-5" aria-hidden="true" />}</span><h3 className="mt-4 font-semibold">{x.title}</h3><p className="mt-2 text-sm text-ink-soft">{x.text}</p></li>; })}</ul>
      </div></section>
      <PriceComparison />
      <section className="section pt-0"><div className="container"><Head title="Pricing questions" /><Faq items={P.faq as [string, string][]} /></div></section>
      <CtaBand title="Ready to choose your plan?" href="#plans" label="Back to plans" />
    </>
  );
}
