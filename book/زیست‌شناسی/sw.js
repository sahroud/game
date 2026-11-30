'use strict';
const CACHE='sahroud-biology-reader-v5';
const CORE=['./reader.html','./index.html'];
const CDN=[
 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js',
 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js',
 'https://cdn.jsdelivr.net/npm/pdfjs-dist@3.11.174/build/pdf.min.js',
 'https://cdn.jsdelivr.net/npm/pdfjs-dist@3.11.174/build/pdf.worker.min.js'
];
const ASSET_PREFIXES=[
 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/',
 'https://cdn.jsdelivr.net/npm/pdfjs-dist@3.11.174/'
];
self.addEventListener('install',event=>{
 event.waitUntil((async()=>{
  const cache=await caches.open(CACHE);
  await cache.addAll(CORE);
  for(const url of CDN){try{const response=await fetch(url,{mode:'cors',cache:'reload'});if(response.ok)await cache.put(url,response.clone());}catch(e){}}
  await self.skipWaiting();
 })());
});
self.addEventListener('activate',event=>{
 event.waitUntil((async()=>{
  const keys=await caches.keys();
  await Promise.all(keys.filter(k=>k.startsWith('sahroud-biology-reader-')&&k!==CACHE).map(k=>caches.delete(k)));
  await self.clients.claim();
 })());
});
self.addEventListener('fetch',event=>{
 const url=new URL(event.request.url);
 if(event.request.method!=='GET')return;
 if(url.origin===self.location.origin){
  event.respondWith((async()=>{
   const cache=await caches.open(CACHE);
   const cached=await cache.match(event.request);
   if(cached)return cached;
   try{const response=await fetch(event.request);if(response.ok)cache.put(event.request,response.clone());return response;}
   catch(e){return (await cache.match('./reader.html'))||Response.error();}
  })());
 }else if(ASSET_PREFIXES.some(prefix=>url.href.startsWith(prefix))){
  event.respondWith((async()=>{const cache=await caches.open(CACHE);const cached=await cache.match(event.request);if(cached)return cached;try{const response=await fetch(event.request);if(response.ok)await cache.put(event.request,response.clone());return response;}catch(e){return Response.error();}})());
 }
});
