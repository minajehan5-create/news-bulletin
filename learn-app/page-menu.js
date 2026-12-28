/* Added by sync.py for the app: the side menu and the learner's own card. The name is optional and is never sent to us. */
const AV = ['🦁', '🐱', '🦊', '🐼', '🦄', '🐬', '🦋', '🦉', '🚀', '⚽', '🌙', '🌸'];
const meOk = m => m && typeof m === 'object' && typeof m.n === 'string' && m.n.length <= 20 && AV.includes(m.a) && Number.isSafeInteger(m.t) ? { n: m.n, a: m.a, t: m.t } : null;
const meNow = () => meOk(load('en-me', null)) || { n: '', a: AV[0], t: 0 };
const esc = s => s.replace(/[&<>"]/g, c => `&#${c.charCodeAt(0)};`);
const mnPriv = PRIVACY_HTML;
let mnEdit = null, mnRemind = '';
const MN = [['#review', '🔁', 'مراجعة اليوم', 'c2'], ['#steps', '📚', 'كل الدروس', 'c5'], ['#games', '🎮', 'الألعاب', 'c7'], ['#dict', '📖', 'القاموس', 'c6'], ['#kids', '🧸', 'للأطفال', 'c4'], ['#cert', '🏅', 'شهاداتي', 'c3'], ['#voic', '🔊', 'صوت النطق', 'c1']];
// the lesson the learner is in, and the one after it
const mnLes = () => { const x = ks[no(les)], l = [[`#lesson-${les}`, LES[les].i, `درسي: ${LES[les].t}`, 'c1']]; if (x) l.push([`#lesson-${x}`, LES[x].i, `التالي: ${LES[x].t}`, 'c3']); return l; };
const mnAt = () => !$('rev').hidden ? '#review' : !$('dic').hidden ? '#dict' : !$('gam').hidden ? '#games' : !$('kid').hidden ? '#kids' : `#lesson-${les}`;
const drawMn = () => {
  const m = meNow(), a = actNow(), days = a.d >= today() - 1 ? a.s : 0, at = mnAt();
  const stars = Object.keys(GI).reduce((x, g) => x + lvStars(g).reduce((p, q) => p + q, 0), 0), done = ks.filter(passed).length;
  $('mn').innerHTML = mnEdit === 'priv'
    ? `<div class="me"><button class="x" data-m="back" aria-label="رجوع">✕</button><b class="nm">الخصوصية والدعم</b></div><div class="pv">${mnPriv}</div>`
    : mnEdit
    ? `<div class="me"><button class="x" data-m="back" aria-label="رجوع">✕</button><span class="av" aria-hidden="true">${mnEdit.a}</span><b class="nm">ملفي</b></div><form><label for="mnn">اسمك أو لقبك</label><input id="mnn" type="text" dir="auto" maxlength="20" autocomplete="off" enterkeyhint="done" value="${esc(mnEdit.n)}"><p>الاسم اختياري. يبقى على هاتفك وفي حسابك على iCloud، ويُكتب على شهادتك.</p><b id="mna">اختر صورتك</b><div class="as" role="group" aria-labelledby="mna">${AV.map(x => `<button type="button" data-a="${x}" aria-pressed="${x === mnEdit.a}">${x}</button>`).join('')}</div><button class="c3" style="width:100%">احفظ</button></form>`
    : `<div class="me"><button class="x" data-m="close" aria-label="إغلاق القائمة">✕</button><span class="av" aria-hidden="true">${m.a}</span><b class="nm">${m.n ? `أهلًا ${esc(m.n)}` : 'أهلًا بك'}</b><button class="ed" data-m="edit">✏️ ${m.t ? 'عدّل ملفي' : 'اكتب اسمك واختر صورتك'}</button><div class="st"><div><b>⭐ ${stars}</b><span>نجوم</span></div><div><b>🔥 ${days}</b><span>أيام متتالية</span></div><div><b>✅ ${done}</b><span>اختبارات مجتازة</span></div></div></div><ul>${[...mnLes(), ...MN].map(([h, i, t, c]) => `<li><a class="${c}" href="${h}" ${h === at ? 'aria-current="page"' : ''}><i>${i}</i>${t}${h === '#review' && left() ? `<small>${left()}</small>` : ''}</a></li>`).join('')}${window.ReactNativeWebView ? `<li><button class="c4" data-m="remind"><i>🔔</i>التذكير اليومي<small>${mnRemind || 'متوقف'}</small></button></li>` : ''}<li><button class="c5" data-m="priv"><i>🔒</i>الخصوصية والدعم</button></li></ul><p class="cr" dir="ltr">Designed by Mina Jehan</p>`;
};
const mnFocus = q => $('mn').querySelector(q)?.focus({ preventScroll: true });
$('mb').onclick = () => { mnEdit = null; drawMn(); $('mn').showModal(); $('mn').scrollTop = 0; };
$('mn').addEventListener('click', e => {
  if (e.target === $('mn')) { const r = $('mn').getBoundingClientRect(); if (e.clientX < r.left) $('mn').close(); return; }
  const a = e.target.closest('a'), b = e.target.closest('button');
  if (a) { $('mn').close(); if (a.hash === location.hash) { e.preventDefault(); route(); } return; }
  if (!b) return;
  if (b.dataset.a) { mnEdit.n = $('mnn').value; mnEdit.a = b.dataset.a; drawMn(); return mnFocus(`[data-a="${b.dataset.a}"]`); }
  const m = b.dataset.m;
  if (m === 'close') $('mn').close();
  else if (m === 'back') { const was = mnEdit === 'priv' ? 'priv' : 'edit'; mnEdit = null; drawMn(); mnFocus(`[data-m=${was}]`); $('mn').querySelector(`[data-m=${was}]`).scrollIntoView({ block: 'nearest' }); }
  else if (m === 'priv') { mnEdit = 'priv'; drawMn(); $('mn').scrollTop = 0; mnFocus('[data-m=back]'); }
  else if (m === 'edit') { mnEdit = { ...meNow() }; drawMn(); $('mn').scrollTop = 0; mnFocus('[data-m=back]'); }
  else if (m === 'remind') window.ReactNativeWebView.postMessage('{"remind":true}');
});
$('mn').addEventListener('submit', e => {
  e.preventDefault(); save('en-me', { n: $('mnn').value.replace(/\s+/g, ' ').trim().slice(0, 20), a: mnEdit.a, t: Date.now() });
  mnEdit = null; drawMn(); drawC(); $('mn').scrollTop = 0; mnFocus('[data-m=edit]');
});
window.appReminder = label => { mnRemind = label; if ($('mn').open && !mnEdit) drawMn(); };
