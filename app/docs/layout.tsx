import { DocsShell } from '@/components/docs/DocsShell';
import { getIndex } from '@/lib/docs';
import { DATA } from '@/lib/data';
export default function DocsLayout({ children }: { children: React.ReactNode }) {
  const d = DATA.docs;
  return <DocsShell docs={getIndex()} cats={[...d.categories].sort((a, b) => a.order - b.order)} placeholder={d.searchPlaceholder} title={d.title}>{children}</DocsShell>;
}
