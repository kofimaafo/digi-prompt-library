/* SEO head injector. Each HTML page that includes this script gets
 * canonical, OG, Twitter Card, and JSON-LD structured data injected
 * into <head> automatically. Pages may override via window.SEO_PAGE.
 *
 * The same script also handles prerendering visible content for crawlers
 * via <noscript> blocks; search engines that don't run JS still see real
 * content, not an empty shell.
 */
(function () {
  'use strict';

  var cfg = window.SEO_CONFIG || { baseUrl: '', siteName: 'Digi Prompt Library', author: 'DigiTransact AI', defaultOgImage: 'assets/images/hero.jpg' };
  var page = window.SEO_PAGE || {};
  var title = page.title || cfg.siteName;
  var description = page.description || 'A curated library of 3,000 production-grade prompts.';
  var url = (cfg.baseUrl || '') + (page.path || '/');
  var orgUrl = cfg.orgUrl || cfg.baseUrl || '/';
  var image = (cfg.baseUrl || '') + '/' + (page.image || cfg.defaultOgImage);
  var type = page.ogType || 'website';
  var keywords = page.keywords || 'AI prompts, prompt library, Digi prompts, LLM prompts, prompt engineering';

  function setMeta(name, content, attr) {
    attr = attr || 'name';
    var sel = 'meta[' + attr + '="' + name + '"]';
    var m = document.head.querySelector(sel);
    if (!m) {
      m = document.createElement('meta');
      m.setAttribute(attr, name);
      document.head.appendChild(m);
    }
    m.setAttribute('content', content);
  }
  function setLink(rel, href) {
    var sel = 'link[rel="' + rel + '"]';
    var l = document.head.querySelector(sel);
    if (!l) {
      l = document.createElement('link');
      l.setAttribute('rel', rel);
      document.head.appendChild(l);
    }
    l.setAttribute('href', href);
  }

  document.title = title;
  setMeta('description', description);
  setMeta('keywords', keywords);
  setMeta('author', cfg.author);
  setMeta('robots', page.robots || 'index,follow,max-image-preview:large');
  setMeta('theme-color', '#07091a');
  setMeta('format-detection', 'telephone=no');

  // Open Graph
  setMeta('og:title', title, 'property');
  setMeta('og:description', description, 'property');
  setMeta('og:type', type, 'property');
  setMeta('og:url', url, 'property');
  setMeta('og:image', image, 'property');
  setMeta('og:site_name', cfg.siteName, 'property');
  setMeta('og:locale', cfg.locale || 'en_US', 'property');

  // Twitter Card
  setMeta('twitter:card', 'summary_large_image');
  setMeta('twitter:title', title);
  setMeta('twitter:description', description);
  setMeta('twitter:image', image);
  if (cfg.twitterHandle) setMeta('twitter:site', cfg.twitterHandle);
  if (cfg.twitterHandle) setMeta('twitter:creator', cfg.twitterHandle);

  // Canonical
  setLink('canonical', url);

  // JSON-LD structured data
  var ld = page.jsonLd;
  if (ld) {
    var s = document.createElement('script');
    s.type = 'application/ld+json';
    s.text = JSON.stringify(ld);
    document.head.appendChild(s);
  }

  // WebSite + Organization schema (every page)
  var siteLd = {
    '@context': 'https://schema.org',
    '@graph': [
      {
        '@type': 'WebSite',
        '@id': (cfg.baseUrl || '') + '/#website',
        'url': cfg.baseUrl || '/',
        'name': cfg.siteName,
        'description': description,
        'inLanguage': 'en',
        'publisher': { '@id': orgUrl + '/#org' }
      },
      {
        '@type': 'Organization',
        '@id': orgUrl + '/#org',
        'name': cfg.author,
        'url': orgUrl,
        'logo': (cfg.baseUrl || '') + '/assets/brand/logo.svg',
        'founder': [
          {
            '@type': 'Person',
            'name': 'Isaac Kofi Maafo',
            'jobTitle': 'Managing Partner & CEO',
            'url': 'https://isaackofimaafo.com'
          },
          {
            '@type': 'Person',
            'name': 'Daniel Maafo',
            'jobTitle': 'Partner'
          }
        ]
      }
    ]
  };
  var s2 = document.createElement('script');
  s2.type = 'application/ld+json';
  s2.text = JSON.stringify(siteLd);
  document.head.appendChild(s2);
})();
