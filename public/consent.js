/* Tilewars consent banner. Ad scripts are only loaded after the visitor accepts.
   To add an ad network later, put its script URL in window.TW_AD_SCRIPTS (before this file loads), e.g.
   <script>window.TW_AD_SCRIPTS=['https://example.com/ad.js']</script><script src="/consent.js"></script>
   Never shown on /game, so nothing interrupts a live match. */
(function () {
  var KEY = 'tw_consent';
  if (/^\/game\b/.test(location.pathname)) return;
  var v = null;
  try { v = localStorage.getItem(KEY); } catch (_) {}
  function loadAds() {
    (window.TW_AD_SCRIPTS || []).forEach(function (src) {
      if (!/^https:\/\//.test(src)) return;
      var s = document.createElement('script'); s.async = true; s.src = src; document.head.appendChild(s);
    });
    window.dispatchEvent(new Event('tw-consent-granted'));
  }
  if (v === 'yes') { loadAds(); return; }
  if (v === 'no') return;
  var css = document.createElement('style');
  css.textContent = '#twCk{position:fixed;left:12px;right:12px;bottom:12px;z-index:2147483000;max-width:560px;margin:0 auto;background:#111a15;border:1px solid #1e2e26;border-radius:12px;padding:14px 16px;color:#edf1e6;font:14px/1.5 "DM Sans",system-ui,sans-serif;box-shadow:0 10px 40px rgba(0,0,0,.5)}#twCk p{margin:0 0 10px;color:#cfd8cc}#twCk a{color:#b9f55c}#twCk .r{display:flex;gap:8px}#twCk button{flex:1;padding:10px;border-radius:8px;border:1px solid #1e2e26;background:transparent;color:#edf1e6;font:700 14px "DM Sans",system-ui,sans-serif;cursor:pointer}#twCk button.y{background:#b9f55c;color:#07110d;border-color:#b9f55c}';
  document.head.appendChild(css);
  var b = document.createElement('div'); b.id = 'twCk'; b.setAttribute('role', 'dialog'); b.setAttribute('aria-label', 'Cookie consent');
  b.innerHTML = '<p>Tilewars is free and supported by ads. Ad partners may use cookies to show and measure ads. Ads never appear during a match. <a href="/terms#privacy">Privacy &amp; ads</a></p><div class="r"><button type="button" id="twNo">Decline</button><button type="button" class="y" id="twYes">Accept</button></div>';
  document.body.appendChild(b);
  function done(val) { try { localStorage.setItem(KEY, val); } catch (_) {} b.remove(); if (val === 'yes') loadAds(); }
  document.getElementById('twYes').onclick = function () { done('yes'); };
  document.getElementById('twNo').onclick = function () { done('no'); };
})();
