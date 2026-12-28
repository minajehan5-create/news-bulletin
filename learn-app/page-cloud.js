/* Added by sync.py for the app: passes the page's own transfer code (mvOut, mvIn) to iCloud and back. mvIn only ever adds. */
if (window.ReactNativeWebView) {
  const post = m => window.ReactNativeWebView.postMessage(JSON.stringify(m));
  let ready = false, touched = false, last = null;
  // nothing is written before the copy in iCloud was read, so a new phone never replaces it with less
  const send = () => { if (!ready || !touched) return; const s = mvOut(); if (s !== last) { last = s; post({ save: s }); } };
  const state = () => { const o = {}; for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k !== 'en-voice') o[k] = localStorage.getItem(k); } return JSON.stringify(Object.keys(o).filter(k => !/^(\[\]|\{\}|null)$/.test(o[k])).sort().map(k => [k, o[k]])); };
  window.appProgress = {
    // code: the copy in iCloud, or null. now: take it even if the learner has started
    take: (code, now) => {
      if (!code) { ready = true; return send(); }
      if (touched && !now) { ready = false; return post({ wait: true }); }
      const before = [mvOut(), state()];
      if (!mvIn(code)) return; // unreadable, maybe from a newer version: leave it as it is
      ready = true;
      if (mvOut() !== before[0] && state() !== before[1]) post({ reload: true });
      else send();
    },
  };
  for (const e of ['pointerdown', 'keydown']) addEventListener(e, () => { touched = true; }, true);
  document.addEventListener('visibilitychange', send);
  setInterval(send, 5000);
}
