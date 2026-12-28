// Builds /blog from blog-src/articles/*.md. Run: npm install && npm run build
import { readFileSync, writeFileSync, mkdirSync, readdirSync, copyFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { Marked } from 'marked';

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, '..');
const out = join(root, 'blog');
const read = p => readFileSync(join(here, p), 'utf8');
const config = JSON.parse(read('config.json'));
const links = JSON.parse(read('links.json'));
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const save = (path, text) => { mkdirSync(dirname(path), { recursive: true }); writeFileSync(path, text); };
const longDate = d => new Date(d + 'T00:00:00Z').toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });

for (const [key, l] of Object.entries(links)) {
  for (const f of ['url', 'affiliate']) if (l[f] && !l[f].startsWith('https://')) throw new Error(`links.json: ${key}.${f} must start with https://`);
}

function render(md, file) {
  const used = new Set();
  const marked = new Marked({
    renderer: {
      link({ href, tokens }) {
        const text = this.parser.parseInline(tokens);
        if (href.startsWith('aff:')) {
          const key = href.slice(4), l = links[key];
          if (!l) throw new Error(`${file}: unknown link "${key}"`);
          if (l.affiliate) used.add(l.program);
          const rel = l.affiliate ? 'sponsored noopener' : 'noopener';
          const tag = l.affiliate ? '<span class="aff-tag"> (affiliate link)</span>' : '';
          return `<a href="${esc(l.affiliate || l.url)}" target="_blank" rel="${rel}" data-program="${esc(l.program)}">${text}</a>${tag}`;
        }
        return /^https?:/.test(href) ? `<a href="${esc(href)}" target="_blank" rel="noopener">${text}</a>` : `<a href="${esc(href)}">${text}</a>`;
      }
    }
  });
  const html = marked.parse(md).replace(/<table>/g, '<div class="table-wrap" tabindex="0"><table>').replace(/<\/table>/g, '</table></div>');
  return { html, used: [...used] };
}

function page({ title, description, path, body, jsonld, type = 'website', scripts = [] }) {
  const url = config.site + path;
  const nav = cls => [['/#about', 'About'], ['/#experience', 'Experience'], ['/#projects', 'Projects'], ['/blog/', 'Blog'], ['/#contact', 'Contact'], ['/wellness.html', 'Mindfulness']]
    .map(([h, t]) => `<a href="${h}" class="${cls}${t === 'Blog' && cls === 'nav-link' ? ' active' : ''}">${t}</a>`).join('\n                ');
  return `<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>${esc(title)}</title>
    <meta name="description" content="${esc(description)}">
    <meta name="author" content="${esc(config.author)}">
    <meta name="robots" content="index, follow, max-image-preview:large">
    <link rel="canonical" href="${url}">
    <link rel="icon" type="image/x-icon" href="/favicon.ico">
    <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
    <link rel="alternate" type="application/rss+xml" title="${esc(config.author)}" href="/blog/feed.xml">
    <meta property="og:type" content="${type}">
    <meta property="og:site_name" content="${esc(config.author)}">
    <meta property="og:url" content="${url}">
    <meta property="og:title" content="${esc(title)}">
    <meta property="og:description" content="${esc(description)}">
    <meta property="og:image" content="${config.site}/og-image.png">
    <meta name="twitter:card" content="summary_large_image">
    ${jsonld ? `<script type="application/ld+json">${JSON.stringify(jsonld).replace(/</g, '\\u003c')}</script>` : ''}
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Outfit:wght@500;600;700&display=swap" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/boxicons@2.1.4/css/boxicons.min.css" rel="stylesheet">
    <link rel="stylesheet" href="/styles.css">
    <link rel="stylesheet" href="/blog/blog.css">
    <script>try{document.documentElement.setAttribute('data-theme',localStorage.getItem('theme')||'dark')}catch(e){}</script>
</head>
<body class="blog-body">
    <div class="grid-overlay"></div>
    <header class="navbar">
        <div class="nav-container">
            <a href="/" class="logo"><span class="logo-accent">&lt;</span>Ananya<span class="logo-accent">.G /&gt;</span></a>
            <nav class="nav-links">
                ${nav('nav-link')}
            </nav>
            <div class="nav-actions">
                <button id="theme-toggle" class="theme-btn" aria-label="Toggle theme"><i class="bx bx-sun sun-icon"></i><i class="bx bx-moon moon-icon"></i></button>
                <button class="mobile-menu-toggle" aria-label="Open menu"><i class="bx bx-menu-alt-right"></i></button>
            </div>
        </div>
    </header>
    <div class="drawer-backdrop"></div>
    <div class="mobile-drawer">
        <div>
            <div class="drawer-header"><span class="logo">&lt;Ananya.G /&gt;</span><button class="close-drawer" aria-label="Close menu"><i class="bx bx-x"></i></button></div>
            <nav class="drawer-links">
                ${nav('drawer-link')}
            </nav>
        </div>
    </div>
    <main class="blog-main">
${body}
    </main>
    <footer class="main-footer">
        <div class="footer-container">
            <p class="copyright">&copy; 2026 ${esc(config.author)} &middot; <a href="/blog/disclosure/">Affiliate disclosure</a> &middot; <a href="/blog/feed.xml">RSS</a></p>
            <div class="footer-links">
                <a href="https://linkedin.com/in/ananya-gulati/" target="_blank" rel="noopener" aria-label="LinkedIn"><i class="bx bxl-linkedin"></i></a>
                <a href="https://github.com/ananya-gulati" target="_blank" rel="noopener" aria-label="GitHub"><i class="bx bxl-github"></i></a>
            </div>
        </div>
    </footer>
    <script src="/script.js"></script>
    ${config.googleAnalyticsId ? `<script>window.BLOG_GA=${JSON.stringify(config.googleAnalyticsId)}</script>` : ''}
    <script src="/blog/blog.js"></script>
    ${scripts.map(s => `<script src="/blog/${esc(s)}"></script>`).join('\n    ')}
</body>
</html>
`;
}

const articles = readdirSync(join(here, 'articles')).filter(f => f.endsWith('.md')).map(file => {
  const m = read('articles/' + file).match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!m) throw new Error(`${file}: missing front matter`);
  const meta = Object.fromEntries(m[1].split('\n').map(l => { const i = l.indexOf(':'); return [l.slice(0, i).trim(), l.slice(i + 1).trim()]; }));
  for (const k of ['title', 'description', 'date']) if (!meta[k]) throw new Error(`${file}: missing ${k}`);
  return { ...meta, slug: file.replace(/\.md$/, ''), updated: meta.updated || meta.date, ...render(m[2], file), minutes: Math.max(1, Math.round(m[2].replace(/<[^>]+>/g, ' ').split(/\s+/).length / 220)) };
}).filter(a => a.draft !== 'true').sort((a, b) => b.date.localeCompare(a.date) || (a.order || 9) - (b.order || 9));

const card = a => `            <li><a href="/blog/${a.slug}/"><h2>${esc(a.title)}</h2><p>${esc(a.description)}</p><span class="meta">${longDate(a.date)} &middot; ${a.minutes} min read</span></a></li>`;

for (const a of articles) {
  const url = `${config.site}/blog/${a.slug}/`;
  const others = articles.filter(o => o !== a).slice(0, 3);
  const body = `        <article class="post">
            <p class="crumb"><a href="/blog/">Blog</a></p>
            <h1>${esc(a.title)}</h1>
            <p class="meta">By <a href="/">${esc(config.author)}</a> &middot; ${longDate(a.date)}${a.updated !== a.date ? ` &middot; Updated ${longDate(a.updated)}` : ''} &middot; ${a.minutes} min read</p>
            ${a.used.length ? `<p class="disclosure">This article has affiliate links to ${esc(a.used.join(' and '))}. If you buy through one, I may earn a commission at no extra cost to you. <a href="/blog/disclosure/">How this works</a>.</p>` : ''}
${a.html}
        </article>
        ${others.length ? `<aside class="more"><h2>More articles</h2><ul class="post-list">\n${others.map(card).join('\n').replace(/<(\/?)h2>/g, '<$1h3>')}\n</ul></aside>` : ''}`;
  save(join(out, a.slug, 'index.html'), page({
    title: a.seoTitle || `${a.title} | ${config.author}`, description: a.description, path: `/blog/${a.slug}/`, body, type: 'article',
    scripts: a.scripts ? a.scripts.split(',').map(s => s.trim()) : [],
    jsonld: { '@context': 'https://schema.org', '@type': 'BlogPosting', headline: a.title, description: a.description, datePublished: a.date, dateModified: a.updated, url, mainEntityOfPage: url, image: `${config.site}/og-image.png`, author: { '@type': 'Person', '@id': `${config.site}/#person`, name: config.author, url: `${config.site}/` } }
  }));
}

save(join(out, 'index.html'), page({
  title: `Blog: AI and developer tools | ${config.author}`,
  description: 'Practical notes on running, training and hosting AI models, with the arithmetic shown.',
  path: '/blog/',
  body: `        <div class="post-index">
            <h1>Blog</h1>
            <p class="lede">Practical notes on running, training and hosting AI models, with the arithmetic shown.</p>
            <ul class="post-list">
${articles.map(card).join('\n')}
            </ul>
        </div>`
}));

const active = [...new Set(Object.values(links).filter(l => l.affiliate).map(l => l.program))];
save(join(out, 'disclosure', 'index.html'), page({
  title: `Affiliate disclosure | ${config.author}`, description: 'How affiliate links work on this blog.', path: '/blog/disclosure/',
  body: `        <article class="post">
            <p class="crumb"><a href="/blog/">Blog</a></p>
            <h1>Affiliate disclosure</h1>
            ${active.length
    ? `<p>Some links on this blog are affiliate links. If you sign up or buy through one, the company may pay me a commission or give me account credit. You pay the same price either way.</p><p>I currently have affiliate or referral links with: ${esc(active.join(', '))}.</p>`
    : '<p>There are no active affiliate links on this blog at the moment. If I add any, they will be labelled next to the link and at the top of the article, and the companies will be listed here.</p>'}
            <p>No company pays for a review or sees an article before it is published. Prices and terms change, so each article says when its figures were checked.</p>
            <p>Views here are my own and not those of my employer.</p>
${config.googleAnalyticsId ? '            <p>This blog uses Google Analytics to count visits and clicks on outbound links. Advertising features are switched off.</p>\n' : ''}        </article>`
}));

const rfc = d => new Date(d + 'T00:00:00Z').toUTCString();
save(join(out, 'feed.xml'), `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>${esc(config.author)}</title><link>${config.site}/blog/</link><description>AI and developer tools</description>
${articles.map(a => `<item><title>${esc(a.title)}</title><link>${config.site}/blog/${a.slug}/</link><guid>${config.site}/blog/${a.slug}/</guid><pubDate>${rfc(a.date)}</pubDate><description>${esc(a.description)}</description></item>`).join('\n')}
</channel></rss>
`);

// Sitemap: replace only the blog block, leave other pages alone.
const smPath = join(root, 'sitemap.xml');
const latest = articles.map(a => a.updated).sort().at(-1);
const entries = [['/blog/', latest], ...articles.map(a => [`/blog/${a.slug}/`, a.updated])]
  .map(([p, d]) => `  <url>\n    <loc>${config.site}${p}</loc>\n    <lastmod>${d}</lastmod>\n  </url>`).join('\n');
const sm = readFileSync(smPath, 'utf8').replace(/\s*<!-- blog:start -->[\s\S]*?<!-- blog:end -->/, '')
  .replace(/\s*<\/urlset>/, `\n  <!-- blog:start -->\n${entries}\n  <!-- blog:end -->\n</urlset>`);
writeFileSync(smPath, sm);

for (const f of readdirSync(join(here, 'assets'))) copyFileSync(join(here, 'assets', f), join(out, f));
console.log(`Built ${articles.length} articles. Active affiliate programs: ${active.join(', ') || 'none yet'}. Analytics: ${config.googleAnalyticsId || 'off'}.`);
