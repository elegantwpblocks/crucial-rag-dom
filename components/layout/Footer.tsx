import Image from 'next/image';
import Link from 'next/link';
import { NAV, PRODUCTS, SITE } from '@/lib/site';

export function Footer() {
  return (
    <footer className="bg-brand-950 text-white/80">
      <div className="container grid gap-10 py-16 md:grid-cols-4">
        <div className="md:col-span-2">
          <Image src="/images/brand/logo-light.png" alt="DiviMise" width={150} height={27} />
          <p className="mt-4 max-w-sm text-sm text-white/60">{SITE.description}</p>
        </div>
        <nav aria-label="Footer site links">
          <h2 className="font-display text-sm font-semibold text-white">Explore</h2>
          <ul className="mt-4 space-y-2 text-sm">{NAV.map((n) => <li key={n.href}><Link className="hover:text-white" href={n.href}>{n.label}</Link></li>)}</ul>
        </nav>
        <nav aria-label="Footer product links">
          <h2 className="font-display text-sm font-semibold text-white">Products</h2>
          <ul className="mt-4 space-y-2 text-sm">{PRODUCTS.map((p) => <li key={p.href}><Link className="hover:text-white" href={p.href}>{p.label}</Link></li>)}</ul>
        </nav>
      </div>
      <div className="border-t border-white/10 py-6 text-center text-xs text-white/50">© {new Date().getFullYear()} DiviMise. All rights reserved.</div>
    </footer>
  );
}
