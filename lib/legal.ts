import fs from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';
import { Marked } from 'marked';

/**
 * Legal pages are Markdown files: content/<slug>.md
 * Front matter: title, description (meta), sub (hero subtitle). Rendered to HTML at build time,
 * styled by Tailwind Typography (`prose`) with brand overrides — same pipeline as docs.
 */
const ROOT = path.join(process.cwd(), 'content');
export type Legal = { title: string; description: string; sub: string; html: string; toc: { id: string; text: string }[] };

const slugify = (s: string) => s.toLowerCase().replace(/<[^>]+>/g, '').replace(/[^a-z0-9\s-]/g, '').trim().replace(/\s+/g, '-');
const strip = (s: string) => s.replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/&rsquo;/g, '\u2019');

export function getLegal(slug: string): Legal | null {
  const file = path.join(ROOT, `${slug}.md`);
  if (!fs.existsSync(file)) return null;
  const { data, content } = matter(fs.readFileSync(file, 'utf8'));
  const seen = new Map<string, number>();
  const marked = new Marked({ gfm: true, renderer: {
    heading({ tokens, depth, text }) {
      let id = slugify(text); const n = seen.get(id) ?? 0; seen.set(id, n + 1); if (n) id = `${id}-${n + 1}`;
      return `<h${depth} id="${id}">${this.parser.parseInline(tokens)}</h${depth}>\n`;
    },
  } });
  const html = marked.parse(content) as string;
  const toc = [...html.matchAll(/<h2 id="([^"]+)">([\s\S]*?)<\/h2>/g)].map((m) => ({ id: m[1], text: strip(m[2]) }));
  return { title: data.title, description: data.description ?? '', sub: data.sub ?? '', html, toc };
}
