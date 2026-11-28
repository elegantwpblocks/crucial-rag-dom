import Link from 'next/link';
import { ArrowRight, BookOpen, LifeBuoy, LogIn, type LucideIcon } from 'lucide-react';
import { Head } from '@/components/ui/Head';
import { Faq } from '@/components/ui/Faq';
import { Reveal } from '@/components/motion/Reveal';
import { ContactForm } from '@/components/sections/ContactForm';
import { CtaBand } from '@/components/sections/CtaBand';
import { DATA, ENTRY_PRICE } from '@/lib/data';
const ICONS: Record<string, LucideIcon> = { LogIn, LifeBuoy, BookOpen };
const C = DATA.contact;
export const metadata = { title: 'Contact: Support, Sales & Feature Requests', description: `Questions before you buy, a problem with the plugin, or an idea for a new feature? Contact us with a message and we will reply ${C.responseTime}.`, alternates: { canonical: '/contact' } };
/** Order: promise → 3 self-serve paths (account / support / docs) → routed form → FAQ accordion → CTA. */
export default function Page() {
  return (
    <>
      <section className="section bg-hero-radial pt-32 md:pt-40"><div className="container">
        <Head h1 eyebrow={C.eyebrow} title={C.title} sub={C.sub} />
        <ul className="mx-auto mt-14 grid max-w-5xl gap-6 md:grid-cols-3">{C.cards.map((c, i) => { const I = ICONS[c.icon]; return (
          <li key={c.title}><Reveal delay={i * 0.06} className="h-full"><Link href={c.href} {...(c.external ? { target: '_blank', rel: 'noopener noreferrer' } : {})} className="card card-hover group flex h-full flex-col p-6">
            <span className="flex h-11 w-11 items-center justify-center rounded-xl bg-brand-50 text-brand transition group-hover:bg-brand group-hover:text-white">{I && <I className="h-5 w-5" aria-hidden="true" />}</span>
            <h2 className="mt-4 text-lg font-semibold">{c.title}</h2><p className="mt-2 flex-1 text-sm text-ink-soft">{c.text}</p>
            <span className="mt-4 inline-flex items-center gap-1 text-sm font-semibold text-brand">{c.label}<ArrowRight className="h-4 w-4 transition group-hover:translate-x-1" aria-hidden="true" /></span></Link></Reveal></li>); })}</ul>
        <div className="mt-16"><ContactForm /></div>
      </div></section>
      <section className="section pt-0"><div className="container"><Head eyebrow="FAQ" title="Frequently Asked Questions" /><Faq items={C.faq as [string, string][]} /></div></section>
      <CtaBand title="Grab Today" href="/pricing" label={`Get Woo Toolbox for $${ENTRY_PRICE}`} />
    </>
  );
}
