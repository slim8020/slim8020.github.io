// Run before the first paint. Only an explicit choice is persisted.
(function () {
  const current = document.documentElement.lang;
  const url = new URL(location.href);
  const valid = value => value === 'ko' || value === 'en' || value === 'es';
  const request = url.searchParams.get('lang');
  const key = 'wolha.language';
  let saved;
  try {
    if (valid(request)) localStorage.setItem(key, request);
    saved = localStorage.getItem(key);
  } catch { /* Private browsing may disable storage. */ }

  function regionalDefault() {
    const language = navigator.languages?.[0] || navigator.language || '';
    if (/^es(?:-|$)/i.test(language)) return 'es';
    let zone;
    try { zone = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch {}
    if (zone && !/^(?:Etc\/)?(?:GMT|UTC)$/i.test(zone))
      return zone === 'Asia/Seoul' || zone === 'ROK' ? 'ko' : 'en';
    return /^ko(?:-|$)/i.test(language) ? 'ko' : 'en';
  }
  const fixed = url.pathname.match(/^\/(ko|en|es)\//)?.[1];
  const target = valid(request) ? request : fixed || (valid(saved) ? saved : regionalDefault());
  if (target !== current) {
    url.pathname = target === 'ko' ? '/' : '/' + target + '/';
    if (target !== 'ko' || saved === target) url.searchParams.delete('lang');
    location.replace(url.href);
  } else if (valid(request) && (current !== 'ko' || saved === target)) {
    url.searchParams.delete('lang');
    history.replaceState(null, '', url.href);
  }
})();
