# DiviMise Site — Build Plan (one spec at a time)

| # | Spec | Status |
|---|------|--------|
| 1 | Foundation: Next.js 14 App Router, Tailwind tokens (#2130b7), fonts, layout, header/footer, asset pipeline, route stubs | DONE |
| 2 | Motion kit: 13 GIF/WebM motion illustrations, MotionMedia, Reveal, CountUp (see SPEC-2-RESEARCH.md) | DONE |
| 3 | Home: hero, proof, tabbed demos, 11 extensions, 2 modules, reviews slider, CTA (see SPEC-3-RESEARCH.md) | DONE |
| 4 | Modules + Extensions pages: search, category filter, motion demos, deep links (see SPEC-4-RESEARCH.md) | DONE |
| 5 | Pricing: exact divimise.com plans + price-comparison section, all content in data.json | DONE |
| 6 | Docs (13 guides, markdown folders, search, sidebar, TOC) + Contact (routed form, FAQ, support cards) | DONE |
| 7 | Woo Toolbox landing: sourced problem stats, 11-feature deep-dive, ROI calculator, price comparison, plans + promo, sticky buy bar | DONE |
| 8 | 404 Free Layouts for Divi 5: generated animated 404 layout (SVG to GIF/WebM), anatomy, how-to, data-driven download | DONE (needs real layout file) |
| 9 | SEO + performance + a11y pass: audit script (22/22 pages clean), h1s, titles, canonicals, JSON-LD, 404 page, manifest, headers, contrast | DONE |

## Asset map (public/images)
- brand/: logo, logo-light; favicons in public/ and app/icon.png
- products/: Woo Toolbox featured (1426x796), modules, extensions, square, company logo
- features/: 04-14 extension screenshots (Buy Now ... Call Request) — contain dummy WooCommerce products
- modules/: 01 Product Grid, 02 Product Carousel, 03 card layout settings (Divi builder)

## Rule for motion illustrations (Spec 2)
The supplied screenshots show dummy Woo sample products (e.g. "Album"). Motion illustrations will be
built as live React/CSS mockups with real-world product titles, prices and generated SVG product art,
animated by a scripted cursor (move → click → state change) and scroll-linked reveals.
