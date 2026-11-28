import { Reveal } from '@/components/motion/Reveal';
export function Head({ eyebrow, title, sub, h1 }: { eyebrow?: string; title: string; sub?: string; h1?: boolean }) {
  const H = h1 ? 'h1' : 'h2';
  return (<Reveal className="mx-auto max-w-2xl text-center">{eyebrow && <span className="eyebrow">{eyebrow}</span>}<H className="mt-4 text-display-lg">{title}</H>{sub && <p className="mt-4 text-lg text-ink-soft">{sub}</p>}</Reveal>);
}
