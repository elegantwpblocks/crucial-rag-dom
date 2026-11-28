# Spec 5 — Pricing: research notes
Sources (web search, Nov 2026): Freemius pricing-page best practices; Freemius docs (plans & pricing, checkout social-proofing); "Lifetime license for WordPress plugins – the right way"; Freemius monthly-plan experiment; Thrive Themes pricing-page guide; Divi Extended and TrustRadius for competitor price points.
- If every paid plan has the same features and only license count differs, Freemius recommends a single plan with site-count pricing options → structure used here (1 / 5 / Unlimited sites).
- Freemius's guideline: a lifetime price around 5× annual keeps a plugin business covered → placeholder lifetime = 5× annual.
- Keep design/copy simple; minimise exit points; the final CTA should lead back to the pricing table (Freemius).
- A billing-cycle toggle that reveals savings gives control without clutter (Thrive Themes).
- Freemius experiment: removing the monthly option cut new annual sign-ups by 47% (10 vs 19) because the annual discount lost its anchor → consider offering a monthly cycle in Freemius.
- Freemius Checkout can show a money-back guarantee badge and a testimonial, generated from the refund policy you configure; checkout upsells: monthly→annual, annual→lifetime.
- Reference prices (not shown on site): Woo Essential "starts at $49" (TrustRadius); Divi Plus lifetime listed at $449 (Divi Extended).
## Decisions / what needs you
- PRICING.confirmed = false: all numbers are placeholders and a visible "Preview pricing" notice shows. Edit lib/pricing.ts with real Freemius values + checkout URLs, then set confirmed = true (this also enables `offers` in JSON-LD).
- Money-back badge appears only when refundDays is set (hidden in production by default). Decide the policy in Freemius.
- Support row says "Docs + contact form" (no priority-support or response-time claims).
- Correction: earlier copy said "Divi 5 ready" for Woo Toolbox; that was unverified and has been replaced with "Divi builder-native".

# Spec 6 — Docs + Contact: research notes (source: live divimise.com pages fetched 2026-11-28)
- Contact page on divimise.com: form (name, email, subject, optional message), 3 cards (My Account → /members, Get Support, Documentation), 8-question FAQ, "reply within one business day", "Live chat isn't available yet". No public email address is shown, so none is invented here.
- Form posts to /api/contact → CONTACT_WEBHOOK_URL (see .env.example). Without it the API returns 503 and the UI shows a friendly retry message (and a fallback email once `contact.email` is set in data.json).
- Topic select (pre-sales / support / feature / billing) changes the helper tip + links: that is the "intelligent routing" from the brief.
