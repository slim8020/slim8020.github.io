// 시안 탐색의 현재 위치만 표시한다. 본문과 탐색은 JavaScript 없이도 동작한다.
const previewLinks = document.querySelectorAll('.review-bar nav a');
function markCurrentSection() {
  const target = document.getElementById(location.hash.slice(1) || 'home');
  const section = location.hash === '#palette' ? '#palette'
    : target && document.getElementById('article').contains(target)
      ? '#article' : '#home';
  for (const link of previewLinks) {
    if (link.hash === section) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  }
}
window.addEventListener('hashchange', markCurrentSection);
markCurrentSection();
