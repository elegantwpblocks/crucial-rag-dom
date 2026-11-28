import { NextResponse } from 'next/server';

/**
 * POST /api/contact  { topic, name, email, subject, message, company }
 * - `company` is a honeypot: bots fill it, humans never see it.
 * - Forwards a JSON payload to CONTACT_WEBHOOK_URL. If it is not configured we answer 503 so the UI can show the fallback.
 */
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const clip = (v: unknown, n: number) => String(v ?? '').trim().slice(0, n);
export async function POST(req: Request) {
  let b: Record<string, unknown>;
  try { b = await req.json(); } catch { return NextResponse.json({ error: 'Invalid request.' }, { status: 400 }); }
  if (clip(b.company, 50)) return NextResponse.json({ ok: true }); // honeypot: pretend success
  const m = { topic: clip(b.topic, 40), name: clip(b.name, 120), email: clip(b.email, 200), subject: clip(b.subject, 200), message: clip(b.message, 5000) };
  if (!m.name || !EMAIL.test(m.email) || !m.subject) return NextResponse.json({ error: 'Please add your name, a valid email and a subject.' }, { status: 422 });
  const url = process.env.CONTACT_WEBHOOK_URL;
  if (!url) return NextResponse.json({ error: 'not_configured' }, { status: 503 });
  try {
    const r = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ...m, text: `[${m.topic}] ${m.subject}\nFrom: ${m.name} <${m.email}>\n\n${m.message}`, sentAt: new Date().toISOString() }) });
    if (!r.ok) throw new Error(String(r.status));
    return NextResponse.json({ ok: true });
  } catch { return NextResponse.json({ error: 'send_failed' }, { status: 502 }); }
}
