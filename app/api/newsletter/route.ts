import { NextResponse } from 'next/server';

/**
 * POST /api/newsletter  { email, website }
 * - `website` is a honeypot: bots fill it, humans never see it.
 * - Forwards the subscriber to NEWSLETTER_WEBHOOK_URL. If it is not configured we answer 503 so the UI can show the fallback.
 */
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
export async function POST(req: Request) {
  let b: Record<string, unknown>;
  try { b = await req.json(); } catch { return NextResponse.json({ error: 'Invalid request.' }, { status: 400 }); }
  if (String(b.website ?? '').trim().slice(0, 50)) return NextResponse.json({ ok: true }); // honeypot: pretend success
  const email = String(b.email ?? '').trim().slice(0, 200);
  if (!EMAIL.test(email)) return NextResponse.json({ error: 'Please enter a valid email address.' }, { status: 422 });
  const url = process.env.NEWSLETTER_WEBHOOK_URL;
  if (!url) return NextResponse.json({ error: 'not_configured' }, { status: 503 });
  try {
    const r = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ email, text: `[Newsletter] New subscriber: ${email}`, sentAt: new Date().toISOString() }) });
    if (!r.ok) throw new Error(String(r.status));
    return NextResponse.json({ ok: true });
  } catch { return NextResponse.json({ error: 'send_failed' }, { status: 502 }); }
}
