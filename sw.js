const C='delta-v3';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
 if(r.mode==='navigate'||/\.html$|\/$/.test(u.pathname)){e.respondWith(fetch(r,{cache:'no-cache'}).then(n=>{const k=n.clone();caches.open(C).then(c=>c.put(r,k));return n}).catch(()=>caches.match(r)));return}
 if(u.origin===location.origin&&/\.(png|jpg|json|js|css)$/.test(u.pathname)){e.respondWith(caches.open(C).then(c=>c.match(r).then(m=>m||fetch(r).then(n=>{if(n.ok)c.put(r,n.clone());return n}))));return}});
