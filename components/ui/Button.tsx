import Link from 'next/link';
import { cn } from '@/lib/cn';

type Props = {
  href: string; children: React.ReactNode; variant?: 'primary' | 'secondary' | 'ghost' | 'light';
  size?: 'md' | 'lg'; className?: string; external?: boolean; tabIndex?: number;
};

/**
 * DEV NOTES
 * - Hover: translateY(-2px) + shadow-lift, 200ms out-expo. Active: translateY(0) scale(.98).
 * - Primary uses brand-600; focus ring comes from globals :focus-visible (WCAG 2.4.7).
 */
export function Button({ href, children, variant = 'primary', size = 'md', className, external, tabIndex }: Props) {
  const styles = {
    primary: 'bg-brand text-white shadow-card hover:bg-brand-700 hover:shadow-lift',
    secondary: 'bg-white text-brand border border-brand-200 hover:border-brand hover:bg-brand-50',
    ghost: 'text-ink-soft hover:text-brand hover:bg-brand-50',
    light: 'bg-white text-brand hover:bg-brand-50 shadow-card',
  }[variant];
  return (
    <Link
      href={href}
      tabIndex={tabIndex}
      {...(external ? { target: '_blank', rel: 'noopener noreferrer' } : {})}
      className={cn(
        'inline-flex items-center justify-center gap-2 rounded-xl font-semibold transition duration-200 ease-out-expo hover:-translate-y-0.5 active:translate-y-0 active:scale-[.98]',
        size === 'lg' ? 'px-7 py-4 text-base' : 'px-5 py-2.5 text-sm',
        styles, className,
      )}
    >
      {children}
    </Link>
  );
}
