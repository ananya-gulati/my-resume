// Analytics loads only when a measurement ID is set in blog-src/config.json.
(function () {
  var id = window.BLOG_GA;
  if (!id) return;
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { window.dataLayer.push(arguments); };
  gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
  gtag('js', new Date());
  gtag('config', id, { allow_google_signals: false });
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(id);
  document.head.appendChild(s);
  function track(e) {
    var a = e.target.closest && e.target.closest('a[data-program]');
    if (!a || (e.type === 'auxclick' && e.button !== 1)) return;
    gtag('event', 'program_click', { program: a.dataset.program, article: location.pathname, affiliate: /sponsored/.test(a.rel) ? 'yes' : 'no' });
  }
  document.addEventListener('click', track);
  document.addEventListener('auxclick', track);
})();
