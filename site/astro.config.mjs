// BASE must match BASE in scripts/stage_site.py. A custom domain changes both (site -> the domain, base -> '/').
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import starlightLinksValidator from 'starlight-links-validator';

export default defineConfig({
  // One install guide since 2026-12-14; the old per-assistant addresses land on its sections.
  redirects: {
    '/get/claude': '/rotary-archie/get/install/#claude',
    '/get/chatgpt': '/rotary-archie/get/install/#chatgpt',
    '/get/grok': '/rotary-archie/get/install/#grok',
  },
  site: 'https://project-archie.github.io',
  base: '/rotary-archie',
  integrations: [
    starlight({
      title: 'Project Archie',
      description: 'A community-built reference guide that plugs into your own AI assistant and answers Rotary policy questions with citations to the governing documents.',
      logo: { src: './src/assets/archie.png', alt: 'Archie' },
      favicon: '/favicon.png',
      social: [{ icon: 'github', label: 'Archie on GitHub', href: 'https://github.com/Project-Archie/rotary-archie' }],
      customCss: ['@fontsource/open-sans/400.css', '@fontsource/open-sans/700.css', './src/styles/archie.css'],
      components: { Footer: './src/components/Footer.astro' },
      // the home page is a hand-built Astro page (src/pages/index.astro), which the validator cannot see
      plugins: [starlightLinksValidator({ exclude: ['/rotary-archie/'] })],
      sidebar: [
        'start-here',
        // sidebar labels are short on purpose: Starlight's prev/next cards show the sidebar label (2026-12-21)
        { label: 'Get Archie', items: [
          'get/install',
          { slug: 'get/cli', label: 'Command-line agents' },
          'get/test',
          'get/no-assistant',
          { slug: 'get/update', label: 'Version and updates' },
        ] },
        { label: 'Use Archie', items: [
          'use/prompts',
          { slug: 'use/prompts/basic', label: 'Basic prompts' },
          { slug: 'use/prompts/intermediate', label: 'Intermediate prompts' },
          { slug: 'use/prompts/strategic', label: 'Strategic prompts' },
          { slug: 'use/answers', label: 'Reading an answer' },
          { slug: 'use/memory', label: 'Give Archie memory' },
        ] },
        'customize',
        'companions',
        { label: 'About', items: [{ slug: 'about', label: 'About Archie' }, { slug: 'about/sources', label: 'Document sources' }, 'about/changelog'] },
      ],
    }),
  ],
});
