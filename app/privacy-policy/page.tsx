import { Head } from '@/components/ui/Head';
import { Reveal } from '@/components/motion/Reveal';
import { getLegal } from '@/lib/legal';

const doc = getLegal('privacy-policy')!;

export const metadata = {
  title: doc.title,
  description: doc.description,
  alternates: { canonical: '/privacy-policy' },
};

export default function Page() {
  return (
    <>
      <section className="section bg-hero-radial pt-32 md:pt-40">
        <div className="container">
          <Head h1 eyebrow="Legal" title={doc.title} sub={doc.sub} />
        </div>
      </section>

      <section className="section pt-0">
        <div className="container">
          <div className="mx-auto max-w-3xl">
            <div className="prose prose-slate mt-12 max-w-none prose-headings:scroll-mt-28 prose-headings:font-display prose-a:text-brand prose-a:font-medium prose-strong:text-ink" dangerouslySetInnerHTML={{ __html: doc.html }} />
          </div>
        </div>
      </section>
    </>
  );
}
