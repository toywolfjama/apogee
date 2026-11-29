/* Daily plan, streaks and saved progress for the language courses (Japanese, Mandarin, French).
   Progress saves itself in this browser (localStorage). backup() and restore() move it between devices.
   Other scripts report study with:  LangProg.add(lang, kind)  or  a "margin:xp" event {lang, kind, n}. */
(function () {
  "use strict";
  if (window.LangProg) return;
  const KEY = "margin-lang-progress-v1", CKEY = "margin-chars-v1", SKEY = "apogee-srs-v1";
  const DAY = 864e5, MIN = 6e4;
  const LANGS = ["ja", "zh", "fr"];
  const NAME = { ja: "Japanese", zh: "Mandarin", fr: "French" };
  const NATIVE = { ja: "日本語", zh: "中文", fr: "Français" };
  const COURSE = { japanese: "ja", chinese: "zh", "french-1": "fr" };
  // words = new flashcards a day, chars = new characters a day, ch = lesson chapters a day, rc = character reviews a day (cap)
  const PACES = [
    { id: "relaxed", name: "Relaxed", words: 8, chars: 3, ch: 0.5, rc: 30 },
    { id: "steady", name: "Steady", words: 15, chars: 5, ch: 1, rc: 40 },
    { id: "fast", name: "Fast", words: 25, chars: 8, ch: 1, rc: 50, rec: true },
    { id: "max", name: "All in", words: 40, chars: 12, ch: 2, rc: 70 }];
  const XP = { word: 2, rev: 1, char: 3, charrev: 1, chapter: 10, quiz: 15 };
  const FIELD = { word: "w", rev: "r", char: "c", charrev: "cr", chapter: "ch", quiz: "q" };
  const POOL = { ja: ["ja-hira", "ja-kata", "ja-phrases", "ja-n5", "ja-n4", "ja-n3"], zh: ["zh-zhuyin", "zh-phrases", "zh-l0", "zh-l1", "zh-l2", "zh-l3"], fr: ["fr-words", "fr-verbs"] };
  const SKIP_CH = /^(practice|challenge|exam|review-ch)/;
  const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  const plan = () => window.LANG_PLAN || {};

  /* ---------- storage ---------- */
  let P;
  function load() {
    try { P = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { P = {}; }
    P.pace = P.pace || {}; P.days = P.days || {}; P.les = P.les || {};
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(P)); } catch (e) { } }
  function readJSON(k) { try { return JSON.parse(localStorage.getItem(k)) || {}; } catch (e) { return {}; } }
  load();

  const subs = [];
  function on(fn) { subs.push(fn); }
  function emit() { subs.forEach(fn => { try { fn(); } catch (e) { } }); }
  window.addEventListener("storage", e => { if (e.key === KEY || e.key === CKEY || e.key === SKEY) { load(); emit(); } });

  /* ---------- days (start at 4 a.m., like the flashcards) ---------- */
  const dayKey = (t = Date.now()) => { const d = new Date(t - 4 * 3600e3); return d.getFullYear() + "-" + (d.getMonth() + 1) + "-" + d.getDate(); };
  const dayEnd = () => { const d = new Date(Date.now() - 4 * 3600e3); d.setHours(24, 0, 0, 0); return d.getTime() + 4 * 3600e3; };
  const toDate = k => { const [y, m, d] = k.split("-").map(Number); return new Date(y, m - 1, d, 12); };
  const toKey = d => d.getFullYear() + "-" + (d.getMonth() + 1) + "-" + d.getDate();

  /* ---------- plan ---------- */
  const pace = lang => PACES.find(p => p.id === P.pace[lang]) || PACES[2];
  function setPace(lang, id) {
    if (!PACES.some(p => p.id === id)) return;
    P.pace[lang] = id;
    const r = P.days[dayKey()] && P.days[dayKey()][lang]; if (r) r.g = goal(lang);
    save(); emit();
  }
  const round5 = n => Math.max(5, Math.round(n / 5) * 5);
  const goal = (lang, p = pace(lang)) => round5(p.words * XP.word + (lang === "fr" ? 0 : p.chars * XP.char) + p.ch * XP.chapter);
  const minutes = (lang, p = pace(lang)) => round5((p.words * 85 + (lang === "fr" ? 0 : p.chars * 88)) / 60 + p.ch * 12);
  function rec(lang, k = dayKey(), make) {
    const d = P.days[k] || (make ? (P.days[k] = {}) : null); if (!d) return null;
    if (!d[lang] && make) d[lang] = { xp: 0, g: goal(lang) };
    return d[lang] || null;
  }

  /* ---------- XP ---------- */
  let persistAsked = false;
  function add(lang, kind, n = 1) {
    if (!LANGS.includes(lang) || !XP[kind] || !n) return;
    const r = rec(lang, dayKey(), true), before = r.xp, g = r.g = goal(lang);
    const f = FIELD[kind];
    if (n < 0) n = -Math.min(-n, r[f] || 0);
    r[f] = (r[f] || 0) + n; r.xp = Math.max(0, r.xp + XP[kind] * n);
    save();
    if (before < g && r.xp >= g) {
      const s = streak(lang);
      toast(`<b lang="${lang === "zh" ? "zh-TW" : lang}">${NATIVE[lang]}</b> goal done today. ${s.cur}-day streak${s.cur > 1 ? "" : " started"}.`);
    }
    if (!persistAsked) { persistAsked = true; persist(); }
    emit();
  }
  document.addEventListener("margin:xp", e => { const d = e.detail || {}; add(d.lang, d.kind, d.n === undefined ? 1 : d.n); });

  /* ---------- streaks ---------- */
  // A day counts when that language's daily goal is met. Every 7 days in a row earns a shield (keep up to 2);
  // a shield covers one missed day automatically so a single bad day doesn't reset you.
  function streak(lang) {
    const today = dayKey(), keys = Object.keys(P.days).filter(k => P.days[k][lang] && P.days[k][lang].xp > 0);
    const out = { cur: 0, best: 0, shields: 0, met: false, frozen: new Set(), atRisk: false };
    if (!keys.length) return out;
    const met = k => { const r = P.days[k] && P.days[k][lang]; return !!r && r.xp >= (r.g || goal(lang)); };
    let run = 0, best = 0, shields = 0, since = 0;
    const end = toDate(today);
    for (const d = new Date(Math.min(...keys.map(k => toDate(k).getTime()))); d < end; d.setDate(d.getDate() + 1)) {
      const k = toKey(d);
      if (met(k)) { run++; if (++since >= 7) { since = 0; if (shields < 2) shields++; } }
      else if (run > 0 && shields > 0) { shields--; out.frozen.add(k); }
      else { run = 0; since = 0; }
      best = Math.max(best, run);
    }
    out.met = met(today);
    if (out.met && since + 1 >= 7 && shields < 2) shields++;
    out.cur = run + (out.met ? 1 : 0); out.best = Math.max(best, out.cur); out.shields = shields; out.atRisk = !out.met && run > 0;
    return out;
  }
  function calendar(lang, n = 28) {
    const s = streak(lang), d = toDate(dayKey()), out = [];
    d.setDate(d.getDate() - (n - 1));
    for (let i = 0; i < n; i++, d.setDate(d.getDate() + 1)) {
      const k = toKey(d), r = P.days[k] && P.days[k][lang];
      const st = r && r.xp >= (r.g || goal(lang)) ? "met" : s.frozen.has(k) ? "frozen" : r && r.xp > 0 ? "part" : "none";
      out.push({ k, st, xp: r ? r.xp : 0, today: i === n - 1, date: new Date(d) });
    }
    return out;
  }

  /* ---------- lessons ---------- */
  const U = unit => (P.les[unit] = P.les[unit] || { c: {}, q: {} });
  const isDone = (unit, ch) => !!(P.les[unit] && P.les[unit].c[ch]);
  function mark(lang, unit, ch, done) {
    const u = U(unit);
    if (done && !u.c[ch]) { u.c[ch] = Date.now(); save(); add(lang, "chapter"); toast("Chapter done. +10 XP"); }
    else if (!done && u.c[ch]) { const today = dayKey(u.c[ch]) === dayKey(); delete u.c[ch]; save(); if (today) add(lang, "chapter", -1); else emit(); }
  }
  function quiz(lang, unit, id, right, total) {
    if (!total) return;
    const u = U(unit), pct = Math.round(100 * right / total), prev = u.q[id] || 0;
    if (pct > prev) u.q[id] = pct;
    save();
    if (pct >= 70 && prev < 70) { add(lang, "quiz"); toast(`Quiz passed with ${pct}%. +15 XP`); }
    else emit();
  }
  function lessons(lang) {
    const L = (plan()[lang] || {}).lessons || [];
    let done = 0, total = 0, next = null, today = 0, yday = 0;
    const tk = dayKey(), yk = (() => { const d = toDate(tk); d.setDate(d.getDate() - 1); return toKey(d); })();
    L.forEach(u => u.c.forEach(([id, title]) => {
      total++;
      const t = P.les[u.u] && P.les[u.u].c[id];
      if (t) { done++; const k = dayKey(t); if (k === tk) today++; else if (k === yk) yday++; }
      else if (!next) next = { unit: u.u, unitTitle: u.t, href: u.h + "#" + id, id, title };
    }));
    return { done, total, next, today, yday, units: L };
  }

  /* ---------- flashcards (read from the Anki store) ---------- */
  const langOfDeck = id => /^ja-kanji-/.test(id) ? "" : /^ja-/.test(id) ? "ja" : /^zh-/.test(id) ? "zh" : /^fr-/.test(id) ? "fr" : "";
  function words(lang) {
    const S = readJSON(SKEY), cards = S.cards || {}, now = Date.now(), end = dayEnd(), p = pace(lang);
    const pool = new Set(POOL[lang]); let due = 0, learn = 0, started = 0;
    for (const k in cards) {
      const d = k.slice(0, k.indexOf("::"));
      if (langOfDeck(d) !== lang) continue;
      const st = cards[k];
      if (pool.has(d)) started++;
      if (st.s === "learn" || st.s === "relearn") { if (st.due <= now + 20 * MIN) learn++; }
      else if (st.due <= end) due++;
    }
    const t = (S.days || {})[dayKey()] || { n: {} };
    const newToday = POOL[lang].reduce((a, d) => a + ((t.n || {})[d] || 0), 0);
    const total = (plan()[lang] || {}).words || 0;
    const cap = Math.max(100, p.words * 8);
    return { due: Math.min(due, cap) + learn, dueAll: due + learn, cap, started, total, newToday,
      newLeft: Math.max(0, Math.min(p.words - newToday, total ? total - started : p.words)) };
  }

  /* ---------- characters (read from the trainer's store) ---------- */
  function chars(lang) {
    const p = pace(lang), C = readJSON(CKEY)[lang] || {}, cards = C.cards || {}, now = Date.now();
    const t = (C.days || {})[dayKey()] || {};
    let due = 0, started = 0, known = 0;
    for (const c in cards) { started++; if (cards[c].due <= now) due++; if (cards[c].s >= 6) known++; }
    const total = (plan()[lang] || {}).chars || (window["CHARS_" + lang.toUpperCase()] || { list: [] }).list.length;
    const revToday = t.r || 0, newToday = t.n || 0;
    const revLeft = Math.min(due, Math.max(0, p.rc - revToday));
    const paused = due > p.rc;    // more waiting than a day's reviews: catch up before adding more
    return { due, revLeft, revToday, cap: p.rc, started, known, total, newToday, paused,
      newLeft: paused ? 0 : Math.max(0, Math.min(p.chars - newToday, total - started)) };
  }

  /* ---------- the whole day ---------- */
  function summary(lang) {
    const p = pace(lang), r = rec(lang) || { xp: 0 }, s = streak(lang), w = words(lang), L = lessons(lang);
    const c = lang === "fr" ? null : chars(lang);
    const chNeed = p.ch >= 1 ? Math.max(0, p.ch - L.today) : (L.today || L.yday ? 0 : 1);
    const left = [w.total ? (w.total - w.started) / p.words : 0, c ? (c.total - c.started) / p.chars : 0, (L.total - L.done) / p.ch];
    const days = Math.ceil(Math.max(...left, 0));
    const fin = new Date(); fin.setDate(fin.getDate() + days);
    return { lang, pace: p, goal: goal(lang), xp: r.xp, streak: s, words: w, chars: c, lessons: L, chNeed,
      minutes: minutes(lang), finishDays: days, finish: fin };
  }

  /* ---------- saving ---------- */
  function persist() {
    try { if (navigator.storage && navigator.storage.persist) return navigator.storage.persisted().then(p => p || navigator.storage.persist()).catch(() => false); } catch (e) { }
    return Promise.resolve(false);
  }
  function backup() {
    const data = {};
    for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (/^(margin-|apogee-)/.test(k)) data[k] = localStorage.getItem(k); }
    P.lastBackup = Date.now(); save(); data[KEY] = localStorage.getItem(KEY);
    const blob = new Blob([JSON.stringify({ app: "margin", v: 1, saved: new Date().toISOString(), data })], { type: "application/json" });
    const u = URL.createObjectURL(blob), a = document.createElement("a");
    a.href = u; a.download = "margin-progress-" + dayKey() + ".json"; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(u), 1500);
    emit();
  }
  function restore(file) {
    return file.text().then(t => {
      const o = JSON.parse(t);
      if (o && o.app === "margin" && o.data) { Object.entries(o.data).forEach(([k, v]) => { if (/^(margin-|apogee-)/.test(k)) localStorage.setItem(k, v); }); }
      else if (o && typeof o.cards === "object" && o.days) localStorage.setItem(SKEY, t);      // an older flashcards-only export
      else throw new Error("not a backup");
      load(); emit(); return true;
    });
  }
  function hasData() { return Object.keys(P.days).length > 0 || Object.keys(readJSON(SKEY).cards || {}).length > 0; }

  /* ---------- toast ---------- */
  let toastEl, toastT;
  function toast(html) {
    if (!document.body) return;
    if (!toastEl) { toastEl = document.createElement("div"); toastEl.className = "lp-toast"; toastEl.setAttribute("role", "status"); document.body.appendChild(toastEl); }
    toastEl.innerHTML = html; toastEl.classList.add("show");
    clearTimeout(toastT); toastT = setTimeout(() => toastEl.classList.remove("show"), 3600);
  }

  /* ---------- small UI pieces ---------- */
  const FLAME = '<svg class="lp-flame" viewBox="0 0 16 20" aria-hidden="true"><path d="M8 0c1 4 6 6 6 12a6 6 0 0 1-12 0c0-3 2-5 3-6 0 2 1 3 2 3 0-3-1-6 1-9z"/></svg>';
  function ring(xp, g, size = 34) {
    const r = size / 2 - 3, C = 2 * Math.PI * r, f = Math.min(1, g ? xp / g : 0);
    return `<svg class="lp-ring${f >= 1 ? " full" : ""}" width="${size}" height="${size}" viewBox="0 0 ${size} ${size}" aria-hidden="true"><circle cx="${size / 2}" cy="${size / 2}" r="${r}" class="bg"/><circle cx="${size / 2}" cy="${size / 2}" r="${r}" class="fg" stroke-dasharray="${C}" stroke-dashoffset="${C * (1 - f)}" transform="rotate(-90 ${size / 2} ${size / 2})"/></svg>`;
  }

  /* ---------- course pages: chapter check-off + streak chip ---------- */
  function mountUnit() {
    const body = document.body, lang = COURSE[body.dataset.course], unit = body.dataset.unit;
    if (!lang || !unit || /workshop|vocab/.test(unit)) return;
    const root = body.dataset.root || "";
    const all = [...document.querySelectorAll(".chapter")];
    const chs = all.filter(c => !SKIP_CH.test(c.id));
    if (!chs.length) return;
    chs.forEach(ch => { const b = document.createElement("div"); b.className = "lp-done"; b.dataset.ch = ch.id; const pg = ch.querySelector(":scope > .pager"); pg ? ch.insertBefore(b, pg) : ch.appendChild(b); });
    function paint() {
      const r = rec(lang) || { xp: 0 }, g = goal(lang), s = streak(lang);
      document.querySelectorAll(".lp-done").forEach(b => {
        const done = isDone(unit, b.dataset.ch);
        b.classList.toggle("is-done", done);
        b.innerHTML = done
          ? `<button type="button" class="lp-dbtn on" aria-pressed="true"><span class="ck" aria-hidden="true"></span>Chapter done</button><span class="lp-dm">${r.xp >= g ? "Today's goal is done" : `Today ${r.xp} / ${g} XP`}${s.cur ? ` · ${s.cur}-day streak` : ""} · <a href="${root}languages/index.html#today">Today's plan</a></span>`
          : `<button type="button" class="lp-dbtn" aria-pressed="false"><span class="ck" aria-hidden="true"></span>Mark chapter done</button><span class="lp-dm">+10 XP · today ${r.xp} / ${g} XP</span>`;
      });
      document.querySelectorAll(".chapterbar .chip[data-target]").forEach(c => c.classList.toggle("lp-ok", isDone(unit, c.dataset.target)));
      const chip = document.querySelector(".lb-s");
      if (chip) chip.innerHTML = `${ring(r.xp, g, 24)}<span class="x">${s.met ? "Goal done" : `${r.xp}/${g} XP`}</span>${s.cur ? `${FLAME}<b>${s.cur}</b>` : ""}`;
    }
    document.addEventListener("click", e => {
      const b = e.target.closest(".lp-dbtn"); if (!b) return;
      const ch = b.closest(".lp-done").dataset.ch; mark(lang, unit, ch, !isDone(unit, ch));
    });
    const bar = document.querySelector(".lang-bar");
    if (bar) {
      const a = document.createElement("a"); a.className = "lb-s"; a.href = root + "languages/index.html#today";
      a.title = "Today's goal and streak"; bar.insertBefore(a, bar.firstChild);
    }
    on(paint); paint();
    document.addEventListener("margin:quiz", e => { const d = e.detail || {}; if (d.unit === unit) quiz(lang, unit, d.quiz || "quiz", d.right, d.total); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mountUnit); else mountUnit();

  window.LangProg = { LANGS, NAME, NATIVE, PACES, XP, pace, setPace, goal, minutes, add, rec, streak, calendar, isDone, mark, quiz, lessons,
    words, chars, summary, backup, restore, persist, hasData, on, emit, toast, dayKey, dayEnd, ring, FLAME,
    get lastBackup() { return P.lastBackup || 0; } };
})();
