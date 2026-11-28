/** Native <details> accordion: keyboard + screen-reader friendly, zero JS. Also emits FAQPage JSON-LD. */
export function Faq({ items }: { items: [string, string][] }) {
  const ld = { '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: items.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) };
  return (
    <div className="mx-auto mt-10 max-w-3xl divide-y divide-surface-line rounded-xl2 border border-surface-line bg-white">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ld) }} />
      {items.map(([q, a]) => <details key={q} className="group p-5"><summary className="flex cursor-pointer list-none items-center justify-between gap-4 font-display font-semibold">{q}<span className="text-xl text-brand transition-transform group-open:rotate-45" aria-hidden="true">+</span></summary><p className="mt-3 text-ink-soft">{a}</p></details>)}
    </div>
  );
}
