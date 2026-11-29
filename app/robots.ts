import type { MetadataRoute } from 'next';
import { SITE } from '@/lib/site';

/** Generated statically at build time (next build) → /robots.txt. */
export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      {
        userAgent: '*',
        allow: '/',
        disallow: ['/api/', '/motion-lab'],
      },
    ],
    sitemap: `${SITE.url}/sitemap.xml`,
    host: SITE.url,
  };
}
