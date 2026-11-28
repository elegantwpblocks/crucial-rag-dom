import Link from 'next/link';
import { ArrowRight } from 'lucide-react';
import { Button } from '@/components/ui/Button';
import { MotionMedia } from '@/components/motion/MotionMedia';
import { NAV } from '@/lib/site';
export const metadata = { title: 'Page not found', robots: { index: false } };
/** Branded 404 (Next serves it with a real 404 status). Follows the 404 best practices used by the 404 layout: clear message, helpful links, one action. */
export default function NotFound() {
  return (
    <section className="section bg-hero-radial pt-32 md:pt-40"><div className="container grid items-center gap-12 lg:grid-cols-2">
      <div>
        <span className="eyebrow">Error 404</span>
        <h1 className="mt-5 text-display-xl">This page wandered off</h1>
        <p className="mt-5 max-w-xl text-lg text-ink-soft">The link may be broken or the page has moved. Try one of these instead.</p>
        <ul className="mt-6 flex flex-wrap gap-2">{NAV.map((n) => <li key={n.href}><Link href={n.href} className="inline-flex items-center gap-1 rounded-full bg-brand-50 px-4 py-2 text-sm font-semibold text-brand transition hover:bg-brand hover:text-white">{n.label}<ArrowRight className="h-3.5 w-3.5" aria-hidden="true" /></Link></li>)}</ul>
        <div className="mt-8"><Button href="/" size="lg">Back to home</Button></div>
      </div>
      <MotionMedia slug="404-layout" ratio="960/612" className="shadow-lift" />
    </div></section>
  );
}
