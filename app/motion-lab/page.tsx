import { MotionMedia } from '@/components/motion/MotionMedia';
import { Reveal } from '@/components/motion/Reveal';
import { CountUp } from '@/components/motion/CountUp';
import { MOTION, type MotionSlug } from '@/lib/media';
export const metadata = { title: 'Motion Lab', robots: { index: false } };
/** Internal QA page for Spec 2 — remove or keep noindex before launch. */
export default function Page() {
  return (
    <section className="section pt-36"><div className="container">
      <h1 className="text-display-lg">Motion kit</h1><p className="mt-2 text-ink-soft"><CountUp value={13} /> motion illustrations</p>
      <div className="mt-10 grid gap-8 md:grid-cols-2 lg:grid-cols-3">{(Object.keys(MOTION) as MotionSlug[]).map((s, i) => <Reveal key={s} delay={(i % 3) * 0.06}><MotionMedia slug={s} ratio={s.startsWith('product-') ? '1374/595' : undefined} /><p className="mt-3 font-semibold">{MOTION[s]}</p></Reveal>)}</div>
    </div></section>
  );
}
