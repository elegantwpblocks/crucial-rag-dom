import Image from 'next/image';
import Link from 'next/link';
import { ArrowRight, Check } from 'lucide-react';
import { Head } from '@/components/ui/Head';
import { Reveal } from '@/components/motion/Reveal';
import { MotionMedia } from '@/components/motion/MotionMedia';
import { CtaBand } from '@/components/sections/CtaBand';
export const metadata = { title: 'Divi WooCommerce Modules — Product Grid & Carousel', description: 'Design WooCommerce product grids and carousels visually in the Divi builder, with quick view, wishlist, compare and full card-layout control.', alternates: { canonical: '/modules' } };
const MODS = [
  { id: 'product-grid', slug: 'product-grid' as const, ratio: '1374/595', name: 'Product Grid', lead: 'A WooCommerce product grid you design visually in Divi.', pts: ['Sale and new badges, star ratings and prices on every card', 'Quick view, wishlist and compare icons on hover', 'Add to cart and Add to compare buttons per card', 'Built-in pagination'] },
  { id: 'product-carousel', slug: 'product-carousel' as const, ratio: '1286/577', name: 'Product Carousel', lead: 'The same cards as a swipeable slider.', pts: ['Same card design and badges as the grid', 'Slide indicators and swipe on touch screens', 'Select Options for variable products', 'Quick view, wishlist and compare on hover'] },
];
/** Only two modules exist today, so this page goes deep on each (no padded catalogue). Alternating layout; copy bullets are taken from the real module screenshots. */
export default function Page() {
  return (
    <>
      <section className="section bg-hero-radial pt-32 md:pt-40"><div className="container">
        <Head h1 eyebrow="2 Divi modules" title="Design product listings visually" sub="Style every card element with Divi’s own design controls — no CSS needed." />
        <div className="mt-16 space-y-24">{MODS.map((m, i) => (
          <div key={m.id} id={m.id} className="grid items-center gap-10 lg:grid-cols-2">
            <Reveal className={i % 2 ? 'lg:order-2' : ''}><h2 className="text-display-md">{m.name}</h2><p className="mt-3 text-lg text-ink-soft">{m.lead}</p><ul className="mt-6 space-y-3">{m.pts.map((p) => <li key={p} className="flex gap-3"><Check className="mt-0.5 h-5 w-5 shrink-0 text-success" aria-hidden="true" /><span>{p}</span></li>)}</ul></Reveal>
            <Reveal delay={0.1}><MotionMedia slug={m.slug} ratio={m.ratio} /></Reveal>
          </div>))}</div>
        <Reveal className="mt-16">
          <div className="flex flex-col items-center gap-4 rounded-xl2 border border-dashed border-brand-200 bg-white/60 px-8 py-10 text-center">
            <span className="eyebrow">Coming soon</span>
            <p className="max-w-md text-lg text-ink-soft">More Divi WooCommerce modules are in the works. If there is one your store needs, tell us and we will build it next.</p>
            <Link href="/contact#form" className="group inline-flex items-center gap-1 font-semibold text-brand">Request a module <ArrowRight className="h-4 w-4 transition group-hover:translate-x-1" aria-hidden="true" /></Link>
          </div>
        </Reveal>
      </div></section>
      <section className="section bg-surface-alt"><div className="container">
        <Head eyebrow="In the Divi builder" title="Pick a card layout, then make it yours" sub="Choose a layout from the module settings and refine colours, spacing and typography." />
        <Reveal className="mx-auto mt-10 max-w-4xl"><Image src="/images/modules/03-card-layout-setting-divi-builder.png" alt="Card layout setting inside the Divi builder module panel" width={1711} height={643} className="rounded-xl2 border border-surface-line bg-white shadow-card" /></Reveal>
      </div></section>
      <CtaBand />
    </>
  );
}
