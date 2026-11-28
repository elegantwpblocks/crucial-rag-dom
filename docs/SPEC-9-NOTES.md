# Spec 9 — SEO, performance, accessibility: what was done
Run `npm run build && npm run audit` (scripts/seo-audit.py). It checks every prerendered page for title length, meta description, exactly one h1,
canonical, og:image, html lang, img alt, heading order, valid JSON-LD and broken internal links. Baseline: 16 issues on 22 pages. Now: 0.

## Fixed
- Missing h1 on Pricing, Contact, Extensions, Modules (Head now takes `h1`).
- Docs: titles over 70 chars (absolute title without the site suffix when long), meta descriptions trimmed to ~160, og:image fallback for docs without a hero image, BreadcrumbList JSON-LD.
- Global canonical removed from the root layout (it pointed every page without its own canonical at the homepage); Home now sets its own title/description/canonical.
- Organization + WebSite JSON-LD site-wide; SoftwareApplication on Home/Pricing/Woo Toolbox; FAQPage on pages with FAQs; ItemList on Extensions; TechArticle on docs.
- Branded app/not-found.tsx (real 404 status, verified), web manifest, sitemap (21 URLs) and robots (hides /motion-lab).
- Headers: nosniff, Referrer-Policy, X-Frame-Options, Permissions-Policy; 7-day cache + stale-while-revalidate on /gifs and /images.
- Contrast (WCAG AA 4.5:1): ink-muted #7a8099 (3.9:1) -> #636a86 (5.3:1); success #12a150 (3.4:1) -> #0b7a3b (5.4:1).
- Hero motion clip loads its poster with high priority (MotionMedia `priority`); all other clips stay preload="none" and play only in view.

## NOT done / needs a real browser
- No Lighthouse / Core Web Vitals numbers: no headless browser could be installed in the build sandbox. Run Lighthouse on the deployed site and check LCP on Home (hero clip).
- hero-scene.gif is ~2.9 MB (fallback only; WebM ~450 KB is what modern browsers load).
- Per-page social images: all pages share the Woo Toolbox featured image.
- Fonts come from Google Fonts at build time via next/font (self-hosted in the output).
