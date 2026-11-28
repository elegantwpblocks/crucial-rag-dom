import { Zap, Palette, BellRing, Eye, Pin, Share2, Flame, PackageCheck, Truck, BarChart3, PhoneCall, type LucideIcon } from 'lucide-react';
import type { MotionSlug } from '@/lib/media';
/** Copy is grounded in the plugin's real features/screenshots. No invented stats, prices or guarantees. */
export const CATS = ['Checkout & order value', 'Urgency & social proof', 'Lead capture & retention', 'Product display'] as const;
export type Cat = (typeof CATS)[number];
export type Ext = { cat: Cat; slug: string; name: string; blurb: string; icon: LucideIcon; motion?: MotionSlug };
export const EXTENSIONS: Ext[] = [
  { cat: 'Checkout & order value', slug: 'buy-now', name: 'Buy Now', blurb: 'A one-click button that skips the cart and sends shoppers straight to checkout.', icon: Zap, motion: 'buy-now' },
  { cat: 'Product display', slug: 'variation-swatches', name: 'Variation Swatches', blurb: 'Colour, image and label swatches instead of dropdowns.', icon: Palette, motion: 'variation-swatches' },
  { cat: 'Lead capture & retention', slug: 'price-drop-notifier', name: 'Price Drop Notifier', blurb: 'Visitors set a target price and are alerted when it drops.', icon: BellRing, motion: 'price-drop-notifier' },
  { cat: 'Lead capture & retention', slug: 'product-stock-notifier', name: 'Product Stock Notifier', blurb: 'Turn “out of stock” into a back-in-stock waitlist.', icon: PackageCheck, motion: 'product-stock-notifier' },
  { cat: 'Urgency & social proof', slug: 'live-visitor', name: 'Live Visitor', blurb: 'Show how many people are viewing a product right now.', icon: Eye, motion: 'live-visitor' },
  { cat: 'Urgency & social proof', slug: 'sales-activity-counter', name: 'Sales Activity Counter', blurb: 'Display recent units sold, e.g. “1 unit sold in the last 5 hours”.', icon: Flame, motion: 'sales-activity-counter' },
  { cat: 'Urgency & social proof', slug: 'quantity-progress-bar', name: 'Quantity Progress Bar', blurb: 'A stock-urgency bar such as “Only 5 pc left”.', icon: BarChart3, motion: 'quantity-progress-bar' },
  { cat: 'Checkout & order value', slug: 'sticky-product', name: 'Sticky Product', blurb: 'Keep price and Add to cart pinned while shoppers scroll.', icon: Pin, motion: 'sticky-product' },
  { cat: 'Checkout & order value', slug: 'free-shipping-threshold', name: 'Free Shipping Threshold', blurb: 'A progress bar that nudges carts toward free shipping.', icon: Truck, motion: 'free-shipping-threshold' },
  { cat: 'Checkout & order value', slug: 'share-cart', name: 'Share Cart', blurb: 'Let customers share a ready-made cart with one click.', icon: Share2, motion: 'share-cart' },
  { cat: 'Lead capture & retention', slug: 'call-request', name: 'Call Request', blurb: 'Collect callback requests by call, SMS or WhatsApp.', icon: PhoneCall, motion: 'call-request' },
];
export const SHOWCASE: MotionSlug[] = ['variation-swatches', 'buy-now', 'quantity-progress-bar', 'sticky-product', 'share-cart', 'product-carousel'];
export const MODULES = [
  { slug: 'product-grid', name: 'Product Grid', blurb: 'Design WooCommerce grids visually in the Divi builder.' },
  { slug: 'product-carousel', name: 'Product Carousel', blurb: 'Swipeable product sliders with full Divi design control.' },
] as const;
// Real reviews only. Placeholders render in development to preview layout and are hidden in production.
export const REVIEWS: { quote: string; name: string; role: string }[] = process.env.NODE_ENV === 'production' ? [] : [
  { quote: 'PLACEHOLDER — replace with a real customer review.', name: 'Customer name', role: 'Role, Company' },
  { quote: 'PLACEHOLDER — second real review goes here.', name: 'Customer name', role: 'Role, Company' },
];
