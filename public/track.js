(function () {
  try {
    var q = new URLSearchParams(location.search), ls = localStorage;
    var vid = ls.getItem('mfVid');
    if (!vid) { vid = Math.random().toString(36).slice(2) + Date.now().toString(36); ls.setItem('mfVid', vid); }
    var page = location.pathname.replace(/\.html$/, '').replace(/\/index$/, '/') || '/';
    var body = { vid: vid, page: page, ref: document.referrer, mob: /Mobi|Android/i.test(navigator.userAgent),
      utm_source: q.get('utm_source') || q.get('ref') || '', utm_medium: q.get('utm_medium') || '', utm_campaign: q.get('utm_campaign') || '' };
    if (!body.utm_source && (q.get('fbclid'))) body.utm_source = 'facebook';
    if (!body.utm_source && (q.get('ttclid'))) body.utm_source = 'tiktok';
    if (!body.utm_source && (q.get('gclid'))) body.utm_source = 'google-ads';
    function send(b) { var s = JSON.stringify(b); if (navigator.sendBeacon) navigator.sendBeacon('/api/track', new Blob([s], { type: 'application/json' })); else fetch('/api/track', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: s, keepalive: true }); }
    send(body);
    window.mfTrack = function (ev) { send({ vid: vid, page: page, ev: ev, src: 'internal' }); };
  } catch (e) {}
})();
