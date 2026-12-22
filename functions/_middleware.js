// Cloudflare Pages Functions middleware shared by noleunja.com and blog.noleunja.com.
// _routes.json limits it to "/": visitors outside Korea are sent to /en/ unless they chose a language.
const CRAWLER = /bot|crawl|spider|slurp|preview|facebookexternalhit/i;
const YEAR = 60 * 60 * 24 * 365;

function redirect(location, cookie) {
  const headers = new Headers({ Location: location, 'Cache-Control': 'no-store', Vary: 'Cookie' });
  if (cookie) headers.set('Set-Cookie', cookie);
  return new Response(null, { status: 302, headers });
}

export async function onRequest({ request, next }) {
  const url = new URL(request.url);
  if (url.pathname !== '/') return next();
  const chosen = url.searchParams.get('lang');
  if (chosen === 'ko' || chosen === 'en') {
    // One cookie for both sites, so a choice on the homepage also holds on the blog.
    const domain = url.hostname === 'noleunja.com' || url.hostname.endsWith('.noleunja.com') ? '; Domain=noleunja.com' : '';
    return redirect(chosen === 'en' ? '/en/' : '/', `lang=${chosen}; Path=/; Max-Age=${YEAR}; SameSite=Lax; Secure${domain}`);
  }
  const saved = /(?:^|;\s*)lang=(ko|en)(?:;|$)/.exec(request.headers.get('Cookie') || '')?.[1];
  const country = request.cf?.country;
  // Crawlers keep the Korean root so both languages get indexed through hreflang.
  const english = saved ? saved === 'en' : Boolean(country) && country !== 'KR' && !CRAWLER.test(request.headers.get('User-Agent') || '');
  return english ? redirect('/en/') : next();
}
