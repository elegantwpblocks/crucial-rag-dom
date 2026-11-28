import { Button } from '@/components/ui/Button';
export function CtaBand({ title = 'Give your Divi store the features that convert', href = '/woo-toolbox', label = 'Get Woo Toolbox' }: { title?: string; href?: string; label?: string }) {
  return <section className="section pt-0"><div className="container"><div className="rounded-xl3 bg-brand-gradient p-10 text-center text-white md:p-16"><h2 className="mx-auto max-w-2xl font-display text-display-md !text-white">{title}</h2><Button href={href} variant="light" size="lg" className="mt-8">{label}</Button></div></div></section>;
}
