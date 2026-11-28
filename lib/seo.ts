/** Keep meta descriptions within ~160 chars (cut at a word boundary). */
export const trimDesc = (s: string, n = 160) => (s.length <= n ? s : s.slice(0, n - 1).replace(/\s+\S*$/, '') + '…');
export const DEFAULT_OG = '/images/products/woo-toolbox-featured-image-1426x796.jpg';
