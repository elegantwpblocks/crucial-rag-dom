import type { MetadataRoute } from 'next';
export default function manifest(): MetadataRoute.Manifest {
  return { name: 'DiviMise', short_name: 'DiviMise', description: 'Divi modules and WooCommerce extensions that convert.', start_url: '/', display: 'standalone', background_color: '#ffffff', theme_color: '#2130b7',
    icons: [{ src: '/android-chrome-192x192.png', sizes: '192x192', type: 'image/png' }, { src: '/apple-touch-icon.png', sizes: '180x180', type: 'image/png' }] };
}
