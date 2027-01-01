/* Added by sync.py for the app: passes the page's own transfer code (mvOut, mvIn) to iCloud and back. mvIn only ever adds. */
if (window.ReactNativeWebView) {
  const post = m => window.ReactNativeWebView.postMessage(JSON.stringify(m));
  // the page's own code, then the learner's card (name and picture), which only iCloud gets
  const full = () => { const m = meNow(); return mvOut() + (m.t ? '|' + encodeURIComponent(JSON.stringify(m)) : ''); };
  const addMe = s => { let m; try { m = meOk(JSON.parse(decodeURIComponent(s))); } catch { return; } if (m && m.t > meNow().t && m.t < Date.now() + 864e5) save('en-me', m); };
  let ready = false, touched = false, last = null;
  // nothing is written before the copy in iCloud was read, so a new phone never replaces it with less
  const send = () => { if (!ready || !touched) return; const s = full(); if (s !== last) { last = s; post({ save: s }); } };
  const state = () => { const o = {}; for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k !== 'en-voice') o[k] = localStorage.getItem(k); } return JSON.stringify(Object.keys(o).filter(k => !/^(\[\]|\{\}|null)$/.test(o[k])).sort().map(k => [k, o[k]])); };
  // the certificate: the app opens the phone's share sheet, where the picture can be saved
  window.saveImage = picture => post({ picture });
  window.appProgress = {
    // code: the copy in iCloud, or null. now: take it even if the learner has started
    take: (code, now) => {
      if (!code) { ready = true; return send(); }
      if (touched && !now) { ready = false; return post({ wait: true }); }
      const before = [full(), state()], [code1, card] = code.split('|');
      if (!mvIn(code1)) return; // unreadable, maybe from a newer version: leave it as it is
      if (card) addMe(card);
      ready = true;
      if (full() !== before[0] && state() !== before[1]) post({ reload: true });
      else send();
    },
  };
  for (const e of ['pointerdown', 'keydown']) addEventListener(e, () => { touched = true; }, true);
  document.addEventListener('visibilitychange', send);
  setInterval(send, 5000);
}
