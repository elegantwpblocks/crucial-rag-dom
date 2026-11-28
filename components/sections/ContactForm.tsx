'use client';
import Link from 'next/link';
import { useState } from 'react';
import { CheckCircle2, Loader2, Send } from 'lucide-react';
import { DATA } from '@/lib/data';
const C = DATA.contact;
type State = 'idle' | 'sending' | 'done' | 'error';
const field = 'mt-1.5 w-full rounded-xl border border-surface-line bg-white px-4 py-3 shadow-sm focus:border-brand';
/**
 * Intelligent routing: the topic changes the helper tip + quick links (pre-sales → pricing, support → docs, billing → account)
 * and is sent with the message so it can be triaged. Honeypot field "company" is visually hidden. Status is announced via aria-live.
 */
export function ContactForm() {
  const [topic, setTopic] = useState(C.topics[0].id); const [state, setState] = useState<State>('idle'); const [err, setErr] = useState('');
  const t = C.topics.find((x) => x.id === topic)!;
  async function submit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault(); setState('sending'); setErr('');
    const f = Object.fromEntries(new FormData(e.currentTarget).entries());
    try {
      const r = await fetch('/api/contact', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ...f, topic }) });
      const j = await r.json().catch(() => ({}));
      if (r.ok) { setState('done'); return; }
      setErr(j.error === 'not_configured' || j.error === 'send_failed' ? (C.email ? `We couldn't send that just now. Please email us at ${C.email}.` : "We couldn't send that just now. Please try again later.") : j.error || 'Something went wrong.');
    } catch { setErr('Network error. Please try again.'); }
    setState('error');
  }
  if (state === 'done') return <div role="status" className="card mx-auto max-w-xl p-10 text-center"><CheckCircle2 className="mx-auto h-12 w-12 text-success" aria-hidden="true" /><h3 className="mt-4 text-2xl font-semibold">Message sent</h3><p className="mt-2 text-ink-soft">Thanks! We will reply {C.responseTime}.</p></div>;
  return (
    <form id="form" onSubmit={submit} className="card mx-auto max-w-xl scroll-mt-28 space-y-5 p-8" noValidate={false}>
      <h3 className="text-2xl font-semibold">Send Us a Message</h3>
      <label className="block text-sm font-medium">What is this about?
        <select value={topic} onChange={(e) => setTopic(e.target.value)} className={field}>{C.topics.map((x) => <option key={x.id} value={x.id}>{x.label}</option>)}</select></label>
      <div className="rounded-xl bg-brand-50 p-4 text-sm text-ink-soft" aria-live="polite"><p>{t.tip}</p>{t.links.length > 0 && <p className="mt-2 flex flex-wrap gap-x-4 gap-y-1 font-semibold">{t.links.map((l) => <Link key={l.href} href={l.href} className="text-brand underline-offset-2 hover:underline">{l.label} →</Link>)}</p>}</div>
      <div className="grid gap-5 sm:grid-cols-2">
        <label className="block text-sm font-medium">Your name<input name="name" required autoComplete="name" className={field} /></label>
        <label className="block text-sm font-medium">Your email<input name="email" type="email" required autoComplete="email" className={field} /></label>
      </div>
      <label className="block text-sm font-medium">Subject<input name="subject" required className={field} /></label>
      <label className="block text-sm font-medium">Your message <span className="font-normal text-ink-muted">(optional)</span><textarea name="message" rows={5} className={field} /></label>
      <div className="absolute -left-[9999px]" aria-hidden="true"><label>Company<input name="company" tabIndex={-1} autoComplete="off" /></label></div>
      <button disabled={state === 'sending'} className="inline-flex w-full items-center justify-center gap-2 rounded-xl bg-brand py-3.5 font-semibold text-white shadow-card transition hover:bg-brand-700 disabled:opacity-60">{state === 'sending' ? <><Loader2 className="h-4 w-4 animate-spin" aria-hidden="true" />Sending…</> : <><Send className="h-4 w-4" aria-hidden="true" />Submit</>}</button>
      <p role="alert" className="min-h-5 text-sm text-red-600">{state === 'error' ? err : ''}</p>
      <p className="text-center text-xs text-ink-muted">We reply {C.responseTime}. Live chat isn't available yet.</p>
    </form>
  );
}
