export const SITE = {
  name: 'DiviMise',
  url: 'https://www.divimise.com',
  tagline: 'Supercharge your Divi WooCommerce store',
  description: 'DiviMise builds premium Divi modules and WooCommerce extensions that turn browsers into buyers — Buy Now, swatches, stock urgency, price-drop alerts and more.',
};

export const NAV = [
  { label: 'Home', href: '/' },
  { label: 'Modules', href: '/modules' },
  { label: 'Extensions', href: '/extensions' },
  { label: 'Pricing', href: '/pricing' },
  { label: 'Docs', href: '/docs' },
  { label: 'Contact', href: '/contact' },
] as const;

export const PRODUCTS = [
  { label: 'Woo Toolbox', href: '/woo-toolbox', blurb: '11 WooCommerce extensions + 2 modules for Divi' },
  { label: '404 Free Layouts for Divi 5', href: '/404-layouts-divi-5', blurb: 'Free, creative 404 page layouts' },
] as const;
