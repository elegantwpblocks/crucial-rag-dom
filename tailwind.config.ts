import type { Config } from 'tailwindcss';
// eslint-disable-next-line @typescript-eslint/no-require-imports

/**
 * DESIGN TOKENS — everything centres on brand-600 (#2130b7).
 * Use `brand-600` for primary CTAs / active states, `brand-50..200` for tints,
 * `brand-900/950` for dark sections. Never hard-code hex in components.
 */
const config: Config = {
  content: ['./app/**/*.{ts,tsx}', './components/**/*.{ts,tsx}', './lib/**/*.{ts,tsx}'],
  theme: {
    container: { center: true, padding: { DEFAULT: '1.25rem', md: '2rem' }, screens: { '2xl': '1240px' } },
    extend: {
      colors: {
        brand: {
          50: '#eef1ff', 100: '#dfe4ff', 200: '#c6cdff', 300: '#a3aeff', 400: '#7683f2',
          500: '#4b5ad6', 600: '#2130b7', 700: '#1a2796', 800: '#162078', 900: '#121a5c', 950: '#0b1038',
          DEFAULT: '#2130b7',
        },
        ink: { DEFAULT: '#0e1330', soft: '#4a5070', muted: '#636a86' },
        surface: { DEFAULT: '#ffffff', alt: '#f6f7fd', line: '#e4e7f5' },
        success: '#0b7a3b',
        warn: '#f5a524',
      },
      fontFamily: {
        sans: ['var(--font-inter)', 'system-ui', 'sans-serif'],
        display: ['var(--font-poppins)', 'var(--font-inter)', 'system-ui', 'sans-serif'],
      },
      fontSize: {
        'display-xl': ['clamp(2.5rem, 5.5vw, 4.5rem)', { lineHeight: '1.05', letterSpacing: '-0.03em', fontWeight: '700' }],
        'display-lg': ['clamp(2rem, 4vw, 3.25rem)', { lineHeight: '1.1', letterSpacing: '-0.025em', fontWeight: '700' }],
        'display-md': ['clamp(1.5rem, 2.6vw, 2.125rem)', { lineHeight: '1.2', letterSpacing: '-0.02em', fontWeight: '600' }],
      },
      borderRadius: { xl2: '1.25rem', xl3: '1.75rem' },
      boxShadow: {
        card: '0 1px 2px rgba(14,19,48,.04), 0 8px 24px -8px rgba(33,48,183,.12)',
        lift: '0 2px 4px rgba(14,19,48,.06), 0 24px 48px -12px rgba(33,48,183,.28)',
        glow: '0 0 0 4px rgba(33,48,183,.18)',
      },
      backgroundImage: {
        'brand-gradient': 'linear-gradient(135deg,#2130b7 0%,#4b5ad6 60%,#7683f2 100%)',
        'hero-radial': 'radial-gradient(60% 60% at 50% 0%, rgba(33,48,183,.14) 0%, rgba(255,255,255,0) 70%)',
        'grid-faint': 'linear-gradient(to right,#e4e7f5 1px,transparent 1px),linear-gradient(to bottom,#e4e7f5 1px,transparent 1px)',
      },
      transitionTimingFunction: { 'out-expo': 'cubic-bezier(.16,1,.3,1)' },
      keyframes: {
        fade: { from: { opacity: '0' }, to: { opacity: '1' } },
        float: { '0%,100%': { transform: 'translateY(0)' }, '50%': { transform: 'translateY(-10px)' } },
        marquee: { from: { transform: 'translateX(0)' }, to: { transform: 'translateX(-50%)' } },
        'topbar-in': { from: { transform: 'translateY(-100%)' }, to: { transform: 'translateY(0)' } },
        sheen: { from: { backgroundPosition: '200% 0' }, to: { backgroundPosition: '-200% 0' } },
        tick: { from: { opacity: '0', transform: 'translateY(-5px)' }, to: { opacity: '1', transform: 'translateY(0)' } },
        'pixel-in': { from: { opacity: '0', transform: 'scale(.3)' }, to: { opacity: '1', transform: 'scale(1)' } },
        'popup-in': {
          '0%': { opacity: '0', transform: 'translateY(24px) scale(.95)' },
          '60%': { opacity: '1', transform: 'translateY(-4px) scale(1.01)' },
          '100%': { opacity: '1', transform: 'translateY(0) scale(1)' },
        },
      },
      animation: {
        float: 'float 6s ease-in-out infinite',
        marquee: 'marquee 40s linear infinite',
        'topbar-in': 'topbar-in .5s cubic-bezier(.16,1,.3,1)',
        sheen: 'sheen 5s linear infinite',
        tick: 'tick .35s cubic-bezier(.16,1,.3,1)',
        'pixel-in': 'pixel-in .4s cubic-bezier(.16,1,.3,1) both',
        'popup-in': 'popup-in .45s cubic-bezier(.16,1,.3,1)',
      },
    },
  },
  plugins: [require('@tailwindcss/typography')],
};
export default config;
