// Faqat shu GitHub Pages loyihasi scope'i uchun kesh.
const PREFIX='satrlab:'+self.registration.scope+':';
const CACHE=PREFIX+'satrlab-1d761990002ab9c7';const FILES=['./', './index.html', './manifest.webmanifest', './assets/css/bank.css', './assets/css/fonts.css', './assets/css/highlight.css', './assets/css/lessons.css', './assets/css/visualizers.css', './assets/css/workspace.css', './assets/icons/icon-192.png', './assets/icons/icon-512.png', './assets/icons/icon.svg', './assets/js/algorithms.js', './assets/js/app.js', './assets/js/automata-lab.js', './assets/js/bank.js', './assets/js/combinatorics-lab.js', './assets/js/content.js', './assets/js/dp-lab.js', './assets/js/foundation-lab.js', './assets/js/lessons.js', './assets/js/matching-lab.js', './assets/js/palindrome-lab.js', './assets/js/player.js', './assets/js/structures-lab.js', './assets/js/suffix-lab.js', './assets/js/workspace.js'];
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
