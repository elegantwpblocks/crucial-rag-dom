'use client';

/**
 * PixelText — renders text as a bitmap grid of glowing cells that build in
 * with a diagonal stagger. Scales to the full width of its container.
 */

const GLYPHS: Record<string, string[]> = {
  '3': ['11110', '00001', '00001', '01110', '00001', '00001', '11110'],
  '0': ['01110', '10001', '10011', '10101', '11001', '10001', '01110'],
  '%': ['11001', '11010', '00010', '00100', '01000', '01011', '10011'],
  ' ': ['00000', '00000', '00000', '00000', '00000', '00000', '00000'],
};

const ROWS = 7;

export function PixelText({ text, className }: { text: string; className?: string }) {
  const glyphs = [...text].map((c) => GLYPHS[c] ?? GLYPHS[' ']);
  const cols = glyphs.length * 5;
  const cells: { on: boolean; delay: number; key: string }[] = [];
  for (let r = 0; r < ROWS; r++) {
    for (let g = 0; g < glyphs.length; g++) {
      for (let c = 0; c < 5; c++) {
        cells.push({ on: glyphs[g][r][c] === '1', delay: (g * 5 + c + r) * 22, key: `${r}-${g}-${c}` });
      }
    }
  }
  return (
    <div
      aria-hidden="true"
      className={className}
      style={{ display: 'grid', gridTemplateColumns: `repeat(${cols}, minmax(0, 1fr))`, gap: 'clamp(2px, 0.6vw, 6px)' }}
    >
      {cells.map((cell) =>
        cell.on ? (
          <div
            key={cell.key}
            className="animate-pixel-in aspect-square rounded-[2px] bg-brand-gradient shadow-glow"
            style={{ animationDelay: `${cell.delay}ms` }}
          />
        ) : (
          <div key={cell.key} className="aspect-square" />
        ),
      )}
    </div>
  );
}
