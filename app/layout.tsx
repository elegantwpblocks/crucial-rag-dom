import type { Metadata, Viewport } from 'next';
import Script from 'next/script';
import { Inter, Poppins } from 'next/font/google';
import './globals.css';
import { Header } from '@/components/layout/Header';
import { Footer } from '@/components/layout/Footer';
import { SaleTopBar } from '@/components/topbars';
import { ExitIntentPopup } from '@/components/popups';
import { SITE } from '@/lib/site';

const inter = Inter({ subsets: ['latin'], variable: '--font-inter', display: 'swap' });
const poppins = Poppins({ subsets: ['latin'], weight: ['500', '600', '700'], variable: '--font-poppins', display: 'swap' });

export const metadata: Metadata = {
  metadataBase: new URL(SITE.url),
  title: { default: `${SITE.name} — ${SITE.tagline}`, template: `%s | ${SITE.name}` },
  description: SITE.description,
  openGraph: { type: 'website', siteName: SITE.name, url: SITE.url, images: [{ url: '/images/products/woo-toolbox-featured-image-1426x796.jpg', width: 1426, height: 796, alt: 'Woo Toolbox for Divi and WooCommerce' }] },
  twitter: { card: 'summary_large_image' },
  verification: { google: 'zz1VA4LNs3488cTqPVLJBpLrVLBOvXDADqaaxRyDVFU' },
};
export const viewport: Viewport = { themeColor: '#2130b7' };

const ORG_LD = { '@context': 'https://schema.org', '@graph': [{ '@type': 'Organization', name: SITE.name, url: SITE.url, logo: `${SITE.url}/images/brand/logo.png` }, { '@type': 'WebSite', name: SITE.name, url: SITE.url }] };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${inter.variable} ${poppins.variable}`}>
      <head>
        <script async src="https://www.googletagmanager.com/gtm.js?id=GTM-5L7W52VL"></script>
        <Script id="gtm-dataLayer" strategy="beforeInteractive">
          {`window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('js', new Date());`}
        </Script>
        <Script id="microsoft-clarity" strategy="afterInteractive">
          {`(function(c,l,a,r,i,t,y){
c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
})(window, document, "clarity", "script", "zl8wc4dr70");`}
        </Script>
      </head>
      <body>
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ORG_LD) }} />
        <a href="#main" className="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-[70] focus:rounded-lg focus:bg-brand focus:px-4 focus:py-2 focus:text-white">Skip to content</a>
        {/* <SaleTopBar /> */}
        <Header />
        <main id="main">{children}</main>
        <Footer />
        {/* <ExitIntentPopup /> */}
      </body>
    </html>
  );
}
