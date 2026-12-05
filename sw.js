// Lets the browser offer "Install Marquee". Everything still comes from the network: the app needs your server anyway.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', () => {});
