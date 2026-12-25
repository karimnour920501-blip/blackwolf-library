const CACHE_NAME = 'bw-library-python-batch02-v14';
const ASSETS = ['./','./index.html','./manifest.json','./icon.svg','./python-examples/01_temperature.py','./python-examples/02_word_count.py','./python-examples/03_budget.py','./python-examples/04_password_generator.py','./python-examples/05_csv_summary.py','./python-examples/06_invoice_calculator.py'];
self.addEventListener('install', event => {
  event.waitUntil(caches.open(CACHE_NAME).then(cache => cache.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith('bw-library-') && k !== CACHE_NAME).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', event => {
  const req = event.request;
  if (req.method !== 'GET' || !req.url.startsWith(self.registration.scope)) return;
  if (req.mode === 'navigate') {
    if (![new URL('./',self.registration.scope).href,new URL('./index.html',self.registration.scope).href].includes(req.url.split('?')[0])) return;
    event.respondWith(fetch(req).then(async response => {
      if (response.ok && [new URL('./',self.registration.scope).href,new URL('./index.html',self.registration.scope).href].includes(req.url.split('?')[0])) {
        try { await (await caches.open(CACHE_NAME)).put('./index.html',response.clone()); } catch {}
      }
      return response;
    }).catch(async () => (await (await caches.open(CACHE_NAME)).match('./index.html')) || Response.error()));
    return;
  }
  if (!ASSETS.some(p => new URL(p,self.registration.scope).href === req.url)) return;
  event.respondWith(caches.open(CACHE_NAME).then(async cache => (await cache.match(req)) || fetch(req)));
});
