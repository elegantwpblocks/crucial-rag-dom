import { Reveal } from '@/components/motion/Reveal';
export function Head({ eyebrow, title, sub }: { eyebrow?: string; title: string; sub?: string }) {
  return (<Reveal className="mx-auto max-w-2xl text-center">{eyebrow && <span className="eyebrow">{eyebrow}</span>}<h2 className="mt-4 text-display-lg">{title}</h2>{sub && <p className="mt-4 text-lg text-ink-soft">{sub}</p>}</Reveal>);
}
