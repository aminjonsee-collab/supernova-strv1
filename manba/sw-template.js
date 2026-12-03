// Faqat shu GitHub Pages loyihasi scope'i uchun kesh.
const PREFIX='satrlab:'+self.registration.scope+':';
const CACHE=PREFIX+'__CACHE__';const FILES=__FILES__;
const SCOPE=new URL(self.registration.scope);
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith(PREFIX)&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==SCOPE.origin||!u.pathname.startsWith(SCOPE.pathname))return;
  // Tashqi judge manzillari va boshqa loyihalarning keshlariga aralashmaymiz.
  e.respondWith(caches.open(CACHE).then(async c=>{
    const cached=await c.match(e.request);
    if(cached)return cached;
    if(e.request.mode==='navigate'&&(u.pathname===SCOPE.pathname||u.pathname===SCOPE.pathname+'index.html')){
      try{return await fetch(e.request)}catch(err){const fallback=await c.match(new URL('index.html',SCOPE).href);if(fallback)return fallback;throw err}
    }
    return fetch(e.request);
  }));
});
