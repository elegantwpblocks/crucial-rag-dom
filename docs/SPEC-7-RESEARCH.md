# Spec 7 — Woo Toolbox landing: research notes
- Page flow follows the earlier plugin-homepage research (Freemius, WP Creative, Thrive): hero answers what/who/next, proof, benefits with visuals, one primary CTA.
- Problem stats (linked on the page): Baymard Institute average documented cart abandonment 70.22% (50 studies, updated Sept 2025); ~40% of shoppers leave because extra costs are too high (Baymard, as reported by WiserNotify, 2026). Dynamic Yield's 12-month figure is higher (77.38%), so 70.22% is the conservative choice.
- ROI calculator: transparent formula (carts = orders ÷ (1 − abandonment), win-back % of abandoned carts, × AOV × 12). Defaults live in data.json (wooToolbox.roi). It is labelled illustrative; no promised uplift.
- Features grouped by outcome (Checkout & order value / Urgency & social proof / Lead capture & retention / Product display) with a "setup guide" link to the real docs for each.
- "Who it's for" maps directly to the three real plans on divimise.com/pricing.
- Sticky buy bar: appears after 700px, hides when #pricing is in view.
- JSON-LD: SoftwareApplication with AggregateOffer (low $29 – high $99, 3 offers) from data.json.
