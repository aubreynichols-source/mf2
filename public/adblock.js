(function () {
  if (sessionStorage.getItem('abSkip')) return;
  var WAIT = 8;
  function blockedByBait() {
    var b = document.createElement('div');
    b.className = 'adsbox ad-banner ad-placement pub_300x250 textads';
    b.style.cssText = 'position:absolute;left:-9999px;top:-9999px;width:300px;height:250px;';
    b.innerHTML = '&nbsp;';
    document.body.appendChild(b);
    var hit = !b.offsetHeight || getComputedStyle(b).display === 'none' || getComputedStyle(b).visibility === 'hidden';
    b.remove();
    return hit;
  }
  function blockedByScript() {
    return fetch('https://abscloud.org/1/d360ca1ac40586643dd8178571d3c608', { mode: 'no-cors', cache: 'no-store' })
      .then(function () { return false; }, function () { return true; });
  }
  function show() {
    if (document.getElementById('abWall')) return;
    var w = document.createElement('div');
    w.id = 'abWall';
    w.style.cssText = 'position:fixed;inset:0;z-index:2147483647;background:rgba(8,10,18,.92);display:flex;align-items:center;justify-content:center;font-family:system-ui,sans-serif;padding:20px;';
    w.innerHTML = '<div style="max-width:420px;background:#151a2b;color:#e8ecf5;border:1px solid #2c3554;border-radius:14px;padding:28px;text-align:center;box-shadow:0 10px 40px rgba(0,0,0,.5)">' +
      '<div style="font-size:40px">🛡️</div>' +
      '<h2 style="margin:8px 0 10px;font-size:22px">Ad blocker detected</h2>' +
      '<p style="margin:0 0 18px;line-height:1.5;color:#b8c0d8">Tilewars is free and ads keep the servers running. Please turn off your ad blocker for <b>tilewars.xyz</b> and reload. Ads never show during a match.</p>' +
      '<button id="abReload" style="background:#4f7cff;color:#fff;border:0;border-radius:10px;padding:12px 22px;font-size:16px;font-weight:600;cursor:pointer;width:100%">I\'ve turned it off, reload</button>' +
      '<div id="abSkipWrap" style="margin-top:16px;font-size:12px;color:#6b7390;min-height:16px">Please wait ' + WAIT + 's…</div></div>';
    document.body.appendChild(w);
    document.documentElement.style.overflow = 'hidden';
    document.getElementById('abReload').onclick = function () { location.reload(); };
    var n = WAIT, wrap = document.getElementById('abSkipWrap');
    var t = setInterval(function () {
      n--;
      if (n > 0) { wrap.textContent = 'Please wait ' + n + 's…'; return; }
      clearInterval(t);
      wrap.innerHTML = '<a href="#" id="abSkip" style="color:#5d6684;text-decoration:underline">No thanks, continue with ads blocked</a>';
      document.getElementById('abSkip').onclick = function (e) {
        e.preventDefault();
        sessionStorage.setItem('abSkip', '1');
        w.remove();
        document.documentElement.style.overflow = '';
      };
    }, 1000);
  }
  function run() {
    setTimeout(function () {
      if (blockedByBait()) return show();
      blockedByScript().then(function (b) { if (b) show(); });
    }, 1200);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();
