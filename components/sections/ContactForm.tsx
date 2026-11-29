'use client';
import { useState } from 'react';
import { CheckCircle2, Loader2, Send } from 'lucide-react';
import { DATA } from '@/lib/data';
const C = DATA.contact;
const field = 'mt-1.5 w-full rounded-xl border border-surface-line bg-white px-4 py-3 shadow-sm focus:border-brand';
/**
 * Submits via AJAX to Web3Forms (https://web3forms.com) so the user stays on the page.
 * `botcheck` is the Web3Forms honeypot. Status is announced via role="status"/"alert".
 */
export function ContactForm() {
  const [status, setStatus] = useState<'idle' | 'sending' | 'sent'>('idle');
  const [err, setErr] = useState('');
  async function submit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const form = e.currentTarget;
    setStatus('sending'); setErr('');
    try {
      const r = await fetch('https://api.web3forms.com/submit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ ...Object.fromEntries(new FormData(form)), access_key: process.env.NEXT_PUBLIC_WEB3FORMS_ACCESS_KEY, from_name: 'Woo Toolbox website' }),
      });
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.success) throw new Error(j.message || "We couldn't send that just now. Please try again.");
      setStatus('sent'); form.reset();
    } catch (error) {
      setErr(error instanceof Error && error.message ? error.message : 'Network error. Please try again.');
      setStatus('idle');
    }
  }
  if (status === 'sent') return <div role="status" className="card mx-auto max-w-xl p-10 text-center"><CheckCircle2 className="mx-auto h-12 w-12 text-success" aria-hidden="true" /><h3 className="mt-4 text-2xl font-semibold">Message sent</h3><p className="mt-2 text-ink-soft">Thanks! We will reply {C.responseTime}.</p></div>;
  return (
    <form id="form" onSubmit={submit} className="card mx-auto max-w-xl scroll-mt-28 space-y-5 p-8">
      <h3 className="text-2xl font-semibold">Send Us a Message</h3>
      <div className="grid gap-5 sm:grid-cols-2">
        <label className="block text-sm font-medium">Your name<input name="name" required autoComplete="name" className={field} /></label>
        <label className="block text-sm font-medium">Your email<input name="email" type="email" required autoComplete="email" className={field} /></label>
      </div>
      <label className="block text-sm font-medium">Your message<textarea name="message" required rows={5} className={field} /></label>
      <input type="checkbox" name="botcheck" tabIndex={-1} aria-hidden="true" className="hidden" />
      <button type="submit" disabled={status === 'sending'} className="inline-flex w-full items-center justify-center gap-2 rounded-xl bg-brand py-3.5 font-semibold text-white shadow-card transition hover:bg-brand-700 disabled:opacity-60">{status === 'sending' ? <><Loader2 className="h-4 w-4 animate-spin" aria-hidden="true" />Sending…</> : <><Send className="h-4 w-4" aria-hidden="true" />Submit</>}</button>
      <p role="alert" className="min-h-5 text-sm text-red-600">{err}</p>
      <p className="text-center text-xs text-ink-muted">We reply {C.responseTime}. Live chat isn't available yet.</p>
    </form>
  );
}
