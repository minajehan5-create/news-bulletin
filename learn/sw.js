/* Keeps the last copy of the page and its fonts, so the lessons open without internet. A new version is always tried first. */
const C='learn-1',FILES=['./','manifest.json','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('learn-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
const keep=(k,r)=>caches.open(C).then(c=>c.put(k,r)).catch(()=>{});
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET')return;
if(q.mode==='navigate'){if(u.pathname!=='/'&&u.pathname!=='/index.html')return;const net=fetch(q).then(r=>{if(r.ok){const p=keep('./',r.clone());try{e.waitUntil(p)}catch{}}return r});
e.respondWith(caches.match('./').then(old=>old?Promise.race([net.then(r=>r.ok?r:old).catch(()=>old),new Promise(d=>setTimeout(d,5000,old))]):net));e.waitUntil(net.catch(()=>{}));return}
if(u.origin===location.origin&&/\/(manifest\.json|icon-\d+\.png)$/.test(u.pathname)||/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname))
e.respondWith(caches.match(q).then(old=>old||fetch(q).then(r=>{if(r.ok||r.type==='opaque'){const p=keep(q,r.clone());try{e.waitUntil(p)}catch{}}return r})))});
