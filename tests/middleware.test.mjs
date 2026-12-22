import test from 'node:test';
import assert from 'node:assert/strict';
import { onRequest } from '../functions/_middleware.js';

const page = new Response('page');
const call = (url, { country, cookie, ua = 'Mozilla/5.0' } = {}) => {
  const headers = new Headers({ 'User-Agent': ua });
  if (cookie) headers.set('Cookie', cookie);
  const request = new Request(url, { headers });
  request.cf = country ? { country } : undefined;
  return onRequest({ request, next: async () => page });
};

test('visitors outside Korea are sent to English, Korea stays', async () => {
  assert.equal((await call('https://noleunja.com/', { country: 'US' })).headers.get('Location'), '/en/');
  assert.equal(await call('https://noleunja.com/', { country: 'KR' }), page);
  assert.equal(await call('https://noleunja.com/', {}), page);
});

test('a saved choice wins over the country', async () => {
  assert.equal(await call('https://blog.noleunja.com/', { country: 'US', cookie: 'a=1; lang=ko' }), page);
  assert.equal((await call('https://blog.noleunja.com/', { country: 'KR', cookie: 'lang=en' })).headers.get('Location'), '/en/');
});

test('?lang= stores the choice for both sites and redirects', async () => {
  const response = await call('https://blog.noleunja.com/?lang=ko', { country: 'US' });
  assert.equal(response.status, 302);
  assert.equal(response.headers.get('Location'), '/');
  assert.match(response.headers.get('Set-Cookie'), /^lang=ko; Path=\/; Max-Age=31536000; SameSite=Lax; Secure; Domain=noleunja.com$/);
  const preview = await call('https://abc.noleunja.pages.dev/?lang=en');
  assert.equal(preview.headers.get('Location'), '/en/');
  assert.doesNotMatch(preview.headers.get('Set-Cookie'), /Domain/);
});

test('crawlers and other paths are never redirected', async () => {
  assert.equal(await call('https://noleunja.com/', { country: 'US', ua: 'Mozilla/5.0 (compatible; Googlebot/2.1)' }), page);
  assert.equal(await call('https://noleunja.com/en/', { country: 'KR' }), page);
  assert.equal(await call('https://noleunja.com/articles/x/', { country: 'US' }), page);
});
