// Run before the first paint. Only an explicit choice is persisted.
(function () {
  const en = document.documentElement.lang === 'en';
  const url = new URL(location.href);
  const valid = value => value === 'ko' || value === 'en';
  const request = url.searchParams.get('lang');
  const key = 'wolha.language';
  let saved;
  try {
    if (valid(request)) localStorage.setItem(key, request);
    saved = localStorage.getItem(key);
  } catch { /* Private browsing may disable storage. */ }

  function regionalDefault() {
    let zone;
    try { zone = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch {}
    if (zone && !/^(?:Etc\/)?(?:GMT|UTC)$/i.test(zone))
      return zone === 'Asia/Seoul' || zone === 'ROK' ? 'ko' : 'en';
    return /^ko(?:-|$)/i.test(navigator.languages?.[0] || navigator.language || '') ? 'ko' : 'en';
  }
  const target = valid(request) ? request : en ? 'en' : valid(saved) ? saved : regionalDefault();
  if ((target === 'en') !== en) {
    url.pathname = target === 'en' ? '/en/' : '/';
    if (target === 'en' || saved === target) url.searchParams.delete('lang');
    location.replace(url.href);
  } else if (valid(request) && (en || saved === target)) {
    url.searchParams.delete('lang');
    history.replaceState(null, '', url.href);
  }
})();
