(function () {
  var ctx = null, on = true, last = null, at = 0;
  var btn = document.createElement('button');
  btn.type = 'button';
  btn.className = 'snd';
  function label() {
    btn.textContent = on ? '🔊' : '🔇';
    btn.setAttribute('aria-label', on ? 'كتم الصوت' : 'تشغيل الصوت');
    btn.title = on ? 'كتم الصوت' : 'تشغيل الصوت';
  }
  // the page may be sandboxed, where storage throws: then the choice lasts for this visit only
  try { on = localStorage.getItem('tick') !== 'off'; } catch (e) {}
  label();
  document.body.appendChild(btn);

  function tick() {
    if (!on || !ctx || ctx.state !== 'running') return;
    var now = performance.now();
    if (now - at < 60) return;
    at = now;
    var t = ctx.currentTime, o = ctx.createOscillator(), g = ctx.createGain();
    o.type = 'triangle';
    o.frequency.setValueAtTime(1500, t);
    o.frequency.exponentialRampToValueAtTime(600, t + 0.03);
    g.gain.setValueAtTime(0.08, t);
    g.gain.exponentialRampToValueAtTime(0.0001, t + 0.04);
    o.connect(g); g.connect(ctx.destination);
    o.start(t); o.stop(t + 0.05);
  }
  // browsers allow sound only after the visitor's first click or key press
  function wake() {
    var A = window.AudioContext || window.webkitAudioContext;
    if (!A) return;
    if (!ctx) ctx = new A();
    if (ctx.state === 'suspended') ctx.resume();
  }
  ['pointerup', 'click', 'keydown'].forEach(function (n) { document.addEventListener(n, wake, { passive: true }); });

  btn.addEventListener('click', function (e) {
    on = !on;
    try { localStorage.setItem('tick', on ? 'on' : 'off'); } catch (x) {}
    label();
  });
  function hit(el) {
    var a = el && el.closest ? el.closest('article') : null;
    if (a && a !== last) tick();
    last = a;
  }
  document.addEventListener('pointerover', function (e) { if (e.pointerType === 'mouse') hit(e.target); }, { passive: true });
  document.addEventListener('touchstart', function (e) { last = null; hit(e.target); }, { passive: true });
})();
