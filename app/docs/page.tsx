import Link from 'next/link';
import { ArrowRight } from 'lucide-react';
import { getIndex } from '@/lib/docs';
import { DATA } from '@/lib/data';
export const metadata = { title: 'Documentation', description: DATA.docs.intro, alternates: { canonical: '/docs' } };
export default function Page() {
  const docs = getIndex();
  return (
    <div>
      <h1 className="text-display-lg">{DATA.docs.title}</h1><p className="mt-3 text-lg text-ink-soft">{DATA.docs.intro}</p>
      {[...DATA.docs.categories].sort((a, b) => a.order - b.order).map((c) => (
        <section key={c.id} className="mt-12" aria-labelledby={`c-${c.id}`}><h2 id={`c-${c.id}`} className="text-2xl font-semibold">{c.label}</h2>
          <ul className="mt-5 grid gap-4 md:grid-cols-2">{docs.filter((d) => d.category === c.id).map((d) => (
            <li key={d.slug}><Link href={`/docs/${d.category}/${d.slug}`} className="card card-hover group flex h-full flex-col p-5"><h3 className="font-semibold group-hover:text-brand">{d.title}</h3><p className="mt-2 line-clamp-3 text-sm text-ink-soft">{d.description}</p><span className="mt-3 inline-flex items-center gap-1 text-sm font-semibold text-brand">Read guide <ArrowRight className="h-4 w-4 transition group-hover:translate-x-1" aria-hidden="true" /></span></Link></li>))}</ul></section>))}
    </div>
  );
}
