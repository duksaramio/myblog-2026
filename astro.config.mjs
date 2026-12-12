// @ts-check
import { defineConfig } from 'astro/config';
import cloudflare from '@astrojs/cloudflare';
import sitemap from '@astrojs/sitemap';

// https://astro.build/config
export default defineConfig({
  site: 'https://duklee.net',
  adapter: cloudflare({
    imageService: 'passthrough',
  }),
  session: false,
  i18n: {
    defaultLocale: 'en',
    locales: ['en', 'ko', 'zh'],
    routing: {
      prefixDefaultLocale: false,
    },
  },
  integrations: [sitemap()],
});
