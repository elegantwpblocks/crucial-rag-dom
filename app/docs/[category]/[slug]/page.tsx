import Link from 'next/link';
import { notFound } from 'next/navigation';
import { ChevronLeft, ChevronRight } from 'lucide-react';
import { getDoc, getIndex } from '@/lib/docs';
import { DATA } from '@/lib/data';
import { SITE } from '@/lib/site';
import { DEFAULT_OG, trimDesc } from '@/lib/seo';

type Params = { category: string; slug: string };
export const dynamicParams = false;
export function generateStaticParams() { return getIndex().map((d) => ({ category: d.category, slug: d.slug })); }
export function generateMetadata({ params }: { params: Params }) {
  const d = getDoc(params.category, params.slug); if (!d) return {};
  const title = d.title.length + 11 > 66 ? { absolute: d.title } : d.title; // keep <title> short enough for search results
  return { title, description: trimDesc(d.description), alternates: { canonical: `/docs/${d.category}/${d.slug}` }, openGraph: { title: d.title, description: trimDesc(d.description), type: 'article', images: [d.image ?? DEFAULT_OG] }, twitter: { card: 'summary_large_image' } };
}
/** Markdown → HTML at build time (lib/docs.ts). Styled by Tailwind Typography (`prose`) with brand overrides. Right rail "On this page" shows on xl+. */
export default function Page({ params }: { params: Params }) {
  const doc = getDoc(params.category, params.slug); if (!doc) notFound();
  const all = getIndex(); const i = all.findIndex((d) => d.category === doc.category && d.slug === doc.slug);
  const prev = all[i - 1]; const next = all[i + 1];
  const cat = DATA.docs.categories.find((c) => c.id === doc.category)?.label;
  const ld = { '@context': 'https://schema.org', '@type': 'TechArticle', headline: doc.title, description: doc.description, url: `${SITE.url}/docs/${doc.category}/${doc.slug}`, publisher: { '@type': 'Organization', name: SITE.name } };
  const crumbs = { '@context': 'https://schema.org', '@type': 'BreadcrumbList', itemListElement: [['Docs', `${SITE.url}/docs`], [cat ?? doc.category, `${SITE.url}/docs`], [doc.title, ld.url]].map(([name, item], n) => ({ '@type': 'ListItem', position: n + 1, name, item })) };
  return (
    <div className="grid gap-10 xl:grid-cols-[minmax(0,1fr)_220px]">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify([ld, crumbs]) }} />
      <article>
        <nav aria-label="Breadcrumb" className="text-sm text-ink-muted"><Link href="/docs" className="hover:text-brand">Docs</Link> / <span>{cat}</span></nav>
        <h1 className="mt-3 text-display-md">{doc.title}</h1>
        {doc.image && /* eslint-disable-next-line @next/next/no-img-element */ <img src={doc.image} alt="" loading="lazy" className="mt-6 rounded-xl2 border border-surface-line" />}
        <div className="prose prose-slate mt-8 max-w-none prose-headings:scroll-mt-28 prose-headings:font-display prose-a:text-brand prose-code:rounded prose-code:bg-brand-50 prose-code:px-1 prose-code:py-0.5 prose-code:text-brand prose-code:before:content-none prose-code:after:content-none prose-pre:bg-ink prose-th:bg-surface-alt prose-th:p-3 prose-td:p-3 prose-table:text-sm" dangerouslySetInnerHTML={{ __html: doc.html }} />
        <div className="mt-14 grid gap-4 border-t border-surface-line pt-8 sm:grid-cols-2">
          {prev ? <Link href={`/docs/${prev.category}/${prev.slug}`} className="card card-hover flex items-center gap-3 p-4"><ChevronLeft className="h-5 w-5 shrink-0 text-brand" aria-hidden="true" /><span><span className="block text-xs text-ink-muted">Previous</span><span className="text-sm font-semibold">{prev.title}</span></span></Link> : <span />}
          {next && <Link href={`/docs/${next.category}/${next.slug}`} className="card card-hover flex items-center justify-end gap-3 p-4 text-right"><span><span className="block text-xs text-ink-muted">Next</span><span className="text-sm font-semibold">{next.title}</span></span><ChevronRight className="h-5 w-5 shrink-0 text-brand" aria-hidden="true" /></Link>}
        </div>
      </article>
      {doc.toc.length > 0 && <aside className="hidden xl:block"><nav aria-label="On this page" className="sticky top-24 max-h-[calc(100vh-7rem)] overflow-y-auto text-sm"><p className="mb-3 font-display text-xs font-semibold uppercase tracking-wider text-ink-muted">On this page</p><ul className="space-y-1.5 border-l border-surface-line">{doc.toc.filter((t) => t.depth === 2 || doc.toc.length < 14).map((t) => <li key={t.id}><a href={`#${t.id}`} className={`block py-0.5 text-ink-soft hover:text-brand ${t.depth === 3 ? 'pl-6' : 'pl-3'}`}>{t.text}</a></li>)}</ul></nav></aside>}
    </div>
  );
}
