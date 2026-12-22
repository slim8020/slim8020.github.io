// Navigation and all article content work without JavaScript.
const tocLinks = [...document.querySelectorAll('.toc a[href^="#"]')];
if ('IntersectionObserver' in window && tocLinks.length) {
  const headings = tocLinks.map(link => document.getElementById(link.hash.slice(1))).filter(Boolean);
  const visible = new Set();
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (entry.isIntersecting) visible.add(entry.target);
      else visible.delete(entry.target);
    }
    const current = headings.find(heading => visible.has(heading));
    if (!current) return;
    for (const link of tocLinks) {
      if (link.hash === `#${current.id}`) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    }
  }, { rootMargin: '-10% 0px -55% 0px' });
  headings.forEach(heading => observer.observe(heading));
}

const english = document.documentElement?.lang === 'en';
if (navigator.clipboard?.writeText) {
  document.querySelectorAll('.prose pre').forEach(pre => {
    const code = pre.querySelector('code');
    if (!code) return;
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'copy-button';
    button.textContent = english ? 'Copy code' : '코드 복사';
    const status = document.createElement('p');
    status.className = 'copy-status';
    status.setAttribute('role', 'status');
    button.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(code.textContent);
        status.textContent = english ? 'Code copied.' : '코드를 복사했습니다.';
      } catch {
        status.textContent = english ? 'Could not copy. Please select the code and copy it manually.' : '복사할 수 없습니다. 코드를 직접 선택해 복사해 주세요.';
      }
    });
    pre.append(button);
    pre.after(status);
  });
}
