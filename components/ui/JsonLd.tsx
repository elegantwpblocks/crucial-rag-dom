import { SITE } from '@/lib/site';
/** SoftwareApplication schema. `offers` is added only when a real price is passed (never invent one). */
export function JsonLd({ name = 'Woo Toolbox', description = SITE.description, price, high, count }: { name?: string; description?: string; price?: string; high?: string; count?: number }) {
  const data = { '@context': 'https://schema.org', '@type': 'SoftwareApplication', name, description, applicationCategory: 'BusinessApplication', operatingSystem: 'WordPress', publisher: { '@type': 'Organization', name: SITE.name, url: SITE.url }, ...(price && { offers: high ? { '@type': 'AggregateOffer', lowPrice: price, highPrice: high, offerCount: count, priceCurrency: 'USD' } : { '@type': 'Offer', price, priceCurrency: 'USD' } }) };
  return <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(data) }} />;
}
