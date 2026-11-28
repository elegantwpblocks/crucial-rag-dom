/**
 * PRICING CONFIG — single source of truth for /pricing and (later) /woo-toolbox.
 * ⚠ confirmed:false → numbers below are PREVIEW placeholders and the UI shows a "Preview pricing" notice.
 * Set confirmed:true after copying real Freemius plan values + checkout URLs.
 * Model: one plan, tiers differ by number of sites (Freemius: when features are identical across paid plans, use a single plan with pricing options).
 * Lifetime placeholder = 5× annual (Freemius guideline for a sustainable lifetime price).
 */
export const PRICING = {
  confirmed: false,
  currency: '$',
  tiers: [
    { id: 'single', name: 'Single Site', sites: '1 site', annual: 49, lifetime: 245, checkout: '#' },
    { id: 'five', name: '5 Sites', sites: 'Up to 5 sites', annual: 99, lifetime: 495, checkout: '#', popular: true },
    { id: 'unlimited', name: 'Unlimited', sites: 'Unlimited sites', annual: 199, lifetime: 995, checkout: '#' },
  ],
  // Refund window: hidden in production until you set a real policy (dev shows 14 days to preview the layout).
  refundDays: process.env.NODE_ENV === 'production' ? null : 14,
} as const;
export const LIFETIME_MULTIPLE = 5;
