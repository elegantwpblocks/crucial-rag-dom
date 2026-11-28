# Spec 8 — 404 Free Layouts for Divi 5: research notes
Sources (web search, Nov 2026): UXPin 404 best practices, Wix, Search Engine Land, HubSpot, Smashing Magazine, Crazy Egg examples, Kontent.ai.
- Every 404 page should have navigation, a clear message, helpful links and ideally a search bar; keep it on-brand (UXPin, Search Engine Land).
- It must return a real 404 status, not 200 (a "soft 404" confuses search engines) (UXPin) → called out in the layout anatomy + FAQ.
- Best examples keep animation subtle and add one conversion path: Marvel (subtle animation + email signup), Spotify (separate sign-up button), HubSpot (blog, product, demo) (Crazy Egg, WP Engine).
- Stat used on the page: a Google Merch Shop study found a single 404 error cut desktop conversion by 57.5% (3.36% → 1.86%), as reported by Kontent.ai (secondary source, labelled).
## Decisions
- User has no layout files, so ONE layout was designed and animated: "Lost Cart" (brand blue, cart-as-zero between two 4s, orbiting magnifier, search typing, link chips, cursor click). Generic "YourBrand" placeholders, original artwork. Regenerate with `python3 scripts/make-404-layout.py` (needs cairosvg + ffmpeg).
- This is the visual design + motion preview only. The actual importable Divi 5 layout file still has to be built in Divi and exported. Put its URL in data.json → layouts404.downloadUrl; until then the page shows "Get notified when it's ready" (links to /contact) instead of a dead download link.
- More layouts = more entries in data.json → layouts404.items.
