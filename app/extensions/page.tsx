import { Head } from '@/components/ui/Head';
import { ExtensionsExplorer } from '@/components/sections/ExtensionsExplorer';
import { CtaBand } from '@/components/sections/CtaBand';
import { EXTENSIONS } from '@/lib/content';
import { SITE } from '@/lib/site';
export const metadata = { title: 'WooCommerce Extensions for Divi', description: 'Buy Now, variation swatches, stock and price-drop notifiers, live visitors, free-shipping bar and more — 11 WooCommerce extensions for Divi.', alternates: { canonical: '/extensions' } };
export default function Page() {
  const ld = { '@context': 'https://schema.org', '@type': 'ItemList', name: 'Woo Toolbox extensions', itemListElement: EXTENSIONS.map((e, i) => ({ '@type': 'ListItem', position: i + 1, name: e.name, url: `${SITE.url}/extensions#${e.slug}` })) };
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ld) }} />
      <section className="section bg-hero-radial pt-32 md:pt-40"><div className="container">
        <Head h1 eyebrow="11 extensions" title="Conversion features, one toggle away" sub="Every extension has its own on/off switch and settings, so your store only loads what it uses." />
        <div className="mt-12"><ExtensionsExplorer /></div>
      </div></section>
      <CtaBand />
    </>
  );
}
