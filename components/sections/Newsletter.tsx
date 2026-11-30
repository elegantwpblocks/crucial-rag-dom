'use client';
import { useMailChimpForm } from 'use-mailchimp-form';
import { CheckCircle2, Loader2, Send } from 'lucide-react';
import { Reveal } from '@/components/motion/Reveal';
import { DATA } from '@/lib/data';
const C = DATA.newsletter;
const MAILCHIMP_URL = process.env.NEXT_PUBLIC_MAILCHIMP_ACTION_URL;
type State = 'idle' | 'sending' | 'done' | 'error';
/**
 * Final CTA band: brand-gradient panel, copy left, signup card right.
 * Posts to the Mailchimp action URL (NEXT_PUBLIC_MAILCHIMP_ACTION_URL); `website` is a honeypot field.
 */
export function Newsletter() {
  const { handleSubmit, success, loading, error, message } = useMailChimpForm(MAILCHIMP_URL ?? '');
  const state: State = success ? 'done' : loading ? 'sending' : error || !MAILCHIMP_URL ? 'error' : 'idle';
  const err = !MAILCHIMP_URL ? "Subscriptions aren't set up just now. Please try again later." : error ? message : '';
  function submit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (!MAILCHIMP_URL) return;
    const f = Object.fromEntries(new FormData(e.currentTarget).entries());
    if (f.website) return;
    handleSubmit({ EMAIL: String(f.email) });
  }
  return (
    <section className="section pt-0" aria-label="Newsletter">
      <div className="container">
        <Reveal>
          <div className="grid grid-cols-1 gap-10 rounded-xl3 bg-brand-gradient p-8 text-white md:grid-cols-[minmax(0,1.15fr)_minmax(0,1fr)] md:items-center md:p-12 lg:p-16">
            <div>
              <span className="inline-flex items-center rounded-full bg-white/15 px-3 py-1 text-xs font-semibold uppercase tracking-wider">{C.eyebrow}</span>
              <h2 className="mt-4 font-display text-display-md !text-white">{C.title}</h2>
              <p className="mt-3 max-w-md text-white/80">{C.sub}</p>
            </div>
            <div className="rounded-xl2 bg-white p-6 text-ink shadow-lift md:p-7">
              {state === 'done' ? (
                <div role="status" className="py-3 text-center">
                  <CheckCircle2 className="mx-auto h-10 w-10 text-success" aria-hidden="true" />
                  <h3 className="mt-3 text-xl font-semibold">{C.doneTitle}</h3>
                </div>
              ) : (
                <form onSubmit={submit}>
                  <label htmlFor="newsletter-email" className="block text-sm font-medium">{C.label}</label>
                  <div className="mt-2 flex flex-col gap-3 sm:flex-row">
                    <input id="newsletter-email" name="email" type="email" required autoComplete="email" placeholder={C.placeholder} className="w-full min-w-0 flex-1 rounded-xl border border-surface-line px-4 py-3 text-base shadow-sm focus:border-brand" />
                    <button type="submit" disabled={state === 'sending'} className="inline-flex shrink-0 items-center justify-center gap-2 rounded-xl bg-brand px-5 py-3 font-semibold text-white shadow-card transition duration-200 ease-out-expo hover:-translate-y-0.5 hover:bg-brand-700 hover:shadow-lift active:translate-y-0 active:scale-[.98] disabled:translate-y-0 disabled:opacity-60">
                      {state === 'sending' ? <><Loader2 className="h-4 w-4 animate-spin" aria-hidden="true" />Subscribing…</> : <><Send className="h-4 w-4" aria-hidden="true" />{C.button}</>}
                    </button>
                  </div>
                  <div className="absolute -left-[9999px]" aria-hidden="true"><label>Website<input name="website" tabIndex={-1} autoComplete="off" /></label></div>
                  <p role="alert" className="mt-2 min-h-5 text-sm text-red-600">{state === 'error' ? err : ''}</p>
                  <p className="text-xs text-ink-muted">{C.note}</p>
                </form>
              )}
            </div>
          </div>
        </Reveal>
      </div>
    </section>
  );
}
