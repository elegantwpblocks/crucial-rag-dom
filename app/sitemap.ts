import type { MetadataRoute } from 'next';
import { NAV, PRODUCTS, SITE } from '@/lib/site';
import { getIndex } from '@/lib/docs';
export default function sitemap(): MetadataRoute.Sitemap {
  const pages = [...NAV, ...PRODUCTS].map((n) => SITE.url + (n.href === '/' ? '' : n.href));
  const docs = getIndex().map((d) => `${SITE.url}/docs/${d.category}/${d.slug}`);
  return [...pages, ...docs].map((url) => ({ url, lastModified: new Date() }));
}
