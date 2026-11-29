import fs from 'node:fs';
import path from 'node:path';
import type { MetadataRoute } from 'next';
import { NAV, PRODUCTS, SITE } from '@/lib/site';
import { getIndex } from '@/lib/docs';
import { DATA } from '@/lib/data';

/**
 * Generated statically at build time (next build) → /sitemap.xml.
 * lastModified comes from real file mtimes so it only changes when content changes.
 */
type Entry = { href: string; file: string; priority: number; changeFrequency: MetadataRoute.Sitemap[number]['changeFrequency'] };

const mtime = (rel: string): Date => {
  const p = path.join(process.cwd(), rel);
  try {
    return fs.statSync(p).mtime;
  } catch {
    return new Date(0);
  }
};

export default function sitemap(): MetadataRoute.Sitemap {
  const entries: Entry[] = [
    { href: '/', file: 'app/page.tsx', priority: 1, changeFrequency: 'weekly' },
    ...NAV.filter((n) => n.href !== '/').map((n) => ({
      href: n.href,
      file: `app${n.href}/page.tsx`,
      priority: n.href === '/modules' || n.href === '/extensions' || n.href === '/pricing' ? 0.9 : 0.7,
      changeFrequency: 'monthly' as const,
    })),
    ...PRODUCTS.map((p) => ({ href: p.href, file: `app${p.href}/page.tsx`, priority: 0.9, changeFrequency: 'monthly' as const })),
    { href: '/privacy-policy', file: 'content/privacy-policy.md', priority: 0.3, changeFrequency: 'yearly' },
    { href: '/terms', file: 'content/terms.md', priority: 0.3, changeFrequency: 'yearly' },
    ...getIndex().map((d) => ({
      href: `/docs/${d.category}/${d.slug}`,
      file: path.join('docs', d.category, `${d.slug}.md`),
      priority: 0.6,
      changeFrequency: 'monthly' as const,
    })),
  ];

  return entries.map(({ href, file, priority, changeFrequency }) => ({
    url: `${SITE.url}${href}`,
    lastModified: mtime(file),
    changeFrequency,
    priority,
  }));
}
