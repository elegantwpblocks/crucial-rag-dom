# Spec 2 — Motion kit: research notes (what the market does)
Sources (web search, Nov 2026) — competitor sites could not be opened directly from this environment, so findings come from vendor listings, Elegant Themes reviews and roundups.
- Woo Essential (Divi Next) is sold as "10+ WooCommerce modules, 80+ layouts, 10+ starter templates" (Elegant Themes listing) → big, countable numbers are the headline proof point.
- Elegant Themes' own Divi ecommerce page shows each capability as its own live demo gallery (products, cart, checkout), and their plugin reviews of Woo Essential use one screenshot per feature (quick view, mini cart, compare) → show the feature, not a generic hero.
- DiviMerc positions itself as "all-in-one, one toolkit instead of five plugins" and was in early-bird waitlist mode (LinkedIn); DiviFlash leads with "70+ modules, 20+ extensions, 800+ layouts" → consolidation message + counters.
- Crocoblock's roundup cites 55–80% cart-abandonment rates as the problem conversion plugins solve → use as a sourced problem statement (verify before publishing).
## Decisions
1. One motion illustration per feature (13), cursor → click → result, from the supplied screenshots (most already show real products: tee, hoodie, shoes; only Buy Now shows the dummy "Album" — replace 04-buy-now.png when a real-product capture is available).
2. Delivered as WebM (≈90 KB) with GIF fallback + poster; plays only in view; poster-only under reduced motion.
3. Regenerate anytime: `python3 scripts/make-gifs.py` (edit target coords per image).
