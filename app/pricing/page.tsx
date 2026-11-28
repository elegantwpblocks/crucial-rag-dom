import { Head } from '@/components/ui/Head';
import { Faq } from '@/components/ui/Faq';
import { JsonLd } from '@/components/ui/JsonLd';
import { PricingTable } from '@/components/sections/PricingTable';
import { CtaBand } from '@/components/sections/CtaBand';
import { PRICING } from '@/lib/pricing';
export const metadata = { title: 'Pricing — Woo Toolbox for Divi', description: 'Choose annual or lifetime Woo Toolbox licenses. Every plan includes all 11 extensions and both Divi modules.', alternates: { canonical: '/pricing' } };
const FAQS: [string, string][] = [
  ['What is included in every plan?', 'Every plan includes all 11 extensions and both Divi modules (Product Grid and Product Carousel). Plans differ only by the number of sites.'],
  ['How are licenses and downloads handled?', 'Purchases, license keys and downloads are managed through Freemius, from your customer account.'],
  ['Can I switch features on and off?', 'Yes. Each extension has its own toggle and settings, so you only run the features you need.'],
  ['Where can I get help?', 'Start with the documentation. If you cannot find an answer, use the contact form and choose the technical support topic.'],
];
export default function Page() {
  const cheapest = Math.min(...PRICING.tiers.map((t) => t.annual));
  return (
    <>
      <JsonLd name="Woo Toolbox" price={PRICING.confirmed ? String(cheapest) : undefined} />
      <section className="section bg-hero-radial pt-32 md:pt-40"><div className="container">
        <Head eyebrow="Pricing" title="One toolbox, every feature included" sub="Pick the number of sites and pay yearly or once. No feature tiers to compare." />
        <div className="mt-12"><PricingTable /></div>
        <Head title="Pricing questions" /><Faq items={FAQS} />
      </div></section>
      <CtaBand title="Ready to choose your plan?" href="#plans" label="Back to plans" />
    </>
  );
}
