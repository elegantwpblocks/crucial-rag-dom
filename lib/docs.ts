import fs from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';
import { Marked } from 'marked';
import { DATA } from '@/lib/data';

/**
 * Docs are Markdown files: /docs/<category>/<slug>.md  (category = folder, slug = file name).
 * Front matter: title, description, image (optional), source (optional). Categories + order live in data.json → docs.categories.
 */
const ROOT = path.join(process.cwd(), 'docs');
export type DocMeta = { category: string; slug: string; title: string; description: string; image?: string; keywords: string };
export type Doc = DocMeta & { html: string; toc: { id: string; text: string; depth: number }[] };

const slugify = (s: string) => s.toLowerCase().replace(/<[^>]+>/g, '').replace(/[^a-z0-9\s-]/g, '').trim().replace(/\s+/g, '-');
const strip = (s: string) => s.replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&#39;/g, "'").replace(/&quot;/g, '"');

function files(category: string) {
  const dir = path.join(ROOT, category);
  return fs.existsSync(dir) ? fs.readdirSync(dir).filter((f) => f.endsWith('.md')).sort() : [];
}
/** Searchable keywords: headings, table "Setting Name" cells and bold list labels. */
function keywordsOf(body: string) {
  const out: string[] = [];
  for (const l of body.split('\n')) {
    const h = l.match(/^#{2,4}\s+(.*)/); if (h) out.push(h[1]);
    const t = l.match(/^\|\s*([^|]+?)\s*\|/); if (t && !/^[-\s]+$/.test(t[1]) && t[1] !== 'Setting Name') out.push(t[1]);
    const b = l.match(/^\s*[-*]\s+\*\*([^*]+)\*\*/); if (b) out.push(b[1]);
  }
  return out.join(' ').replace(/[*`]/g, '').slice(0, 2500);
}
export function getIndex(): DocMeta[] {
  return [...DATA.docs.categories].sort((a, b) => a.order - b.order).flatMap((c) =>
    files(c.id).map((f) => {
      const { data, content } = matter(fs.readFileSync(path.join(ROOT, c.id, f), 'utf8'));
      return { category: c.id, slug: f.replace(/\.md$/, ''), title: data.title, description: data.description ?? '', image: data.image, keywords: keywordsOf(content) };
    }));
}
export function getDoc(category: string, slug: string): Doc | null {
  const file = path.join(ROOT, category, `${slug}.md`);
  if (!DATA.docs.categories.some((c) => c.id === category) || !fs.existsSync(file)) return null;
  const { data, content } = matter(fs.readFileSync(file, 'utf8'));
  const seen = new Map<string, number>();
  const marked = new Marked({ gfm: true, renderer: {
    heading({ tokens, depth, text }) {
      let id = slugify(text); const n = seen.get(id) ?? 0; seen.set(id, n + 1); if (n) id = `${id}-${n + 1}`;
      return `<h${depth} id="${id}">${this.parser.parseInline(tokens)}</h${depth}>\n`;
    },
  } });
  const html = (marked.parse(content) as string).replace(/<table>/g, '<div class="overflow-x-auto"><table>').replace(/<\/table>/g, '</table></div>');
  const toc = [...html.matchAll(/<h([23]) id="([^"]+)">([\s\S]*?)<\/h\1>/g)].map((m) => ({ depth: +m[1], id: m[2], text: strip(m[3]) }));
  return { category, slug, title: data.title, description: data.description ?? '', image: data.image, keywords: '', html, toc };
}
