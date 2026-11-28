# Spec 3 — Home page: research notes
Sources (web search, Nov 2026): Freemius plugin-homepage guide, WPBeginner landing-page tips, WP Creative "high-converting WordPress site 2026", Thrive Themes homepage structure, WisdmLabs homepage redesign, GenerateBlocks hero guide.
- Plugin homepages need a product showcase that demos functionality, obvious social proof, and a brief feature list (Freemius).
- Hero must answer what / who / what next within ~3 seconds; one primary conversion action per page (WP Creative).
- Recommended sequence: Hero → Proof → Benefits → Visuals → Secondary CTA (Thrive) — used for this page.
- Social proof = usage stats, ratings, testimonials with name/title/photo (WPBeginner, eseospace); keep main nav at 5–7 items (WisdmLabs) — ours is 6.
## Decisions
- Hero uses the V-neck tee Variation Swatches motion clip (real product, clear interaction); one primary CTA "Get Woo Toolbox", one text link.
- Proof strip shows only verifiable facts (11 extensions, 2 modules, Divi 5, WooCommerce). No fake user counts, ratings or guarantees.
- Testimonial slider is built but renders only real reviews: edit `REVIEWS` in lib/content.ts (dev shows placeholders; production hides the section until real ones exist).
- JSON-LD SoftwareApplication has no `offers` until real pricing is known.
