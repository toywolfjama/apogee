/* Flashcards with spaced repetition (Anki-style scheduling). Progress lives in localStorage. */
(function () {
  "use strict";
  const KEY = "apogee-srs-v1";
  const MIN = 60e3, DAY = 864e5;
  const LEARN = [1, 10], RELEARN = [10];          // steps in minutes
  const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  const fmt = s => esc(s).replace(/`([^`]+)`/g, "<code>$1</code>");
  const reduce = () => document.body.classList.contains("no-motion") || matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- storage ---------- */
  let S;
  function load() {
    try { S = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { S = {}; }
    S.cards = S.cards || {}; S.days = S.days || {}; S.custom = S.custom || []; S.settings = S.settings || {};
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { } }
  load();

  // a "day" starts at 4 a.m. local time, like Anki
  function dayKey(t = Date.now()) { const d = new Date(t - 4 * 3600e3); return d.getFullYear() + "-" + (d.getMonth() + 1) + "-" + d.getDate(); }
  function dayEnd() { const d = new Date(Date.now() - 4 * 3600e3); d.setHours(24, 0, 0, 0); return d.getTime() + 4 * 3600e3; }
  function today() { const k = dayKey(); return (S.days[k] = S.days[k] || { n: {}, r: 0 }); }

  /* ---------- decks ---------- */
  const app = document.getElementById("srs");
  const GROUPS = (app.dataset.group || "").split(",").filter(Boolean);
  const HIDE = (app.dataset.hide || "").split(",").filter(Boolean);       // e.g. "kanji": those live in the character trainer
  const groupOf = d => d.group || (/^fr/.test(d.id) ? "fr" : "core");
  const KRANK = { kana: 0, zhuyin: 0, phrase: 1 };
  const DECKS = (window.DECKS || []).filter(d => (!GROUPS.length || GROUPS.includes(groupOf(d))) && !HIDE.includes(d.kind))
    .map((d, i) => [d, i]).sort((a, b) => GROUPS.length ? (GROUPS.indexOf(groupOf(a[0])) - GROUPS.indexOf(groupOf(b[0]))) || ((KRANK[a[0].kind] ?? 2) - (KRANK[b[0].kind] ?? 2)) || (a[1] - b[1]) : a[1] - b[1]).map(x => x[0]);
  const MINE = app.dataset.mine || "mine";
  const GNAME = { ja: "日本語 Japanese", zh: "中文 Chinese", fr: "Français French", core: "Courses" };
  let tab = (S.settings.tabs || {})[MINE] || "all";
  function mineCards() { if (MINE === "mine") return S.custom; S.cx = S.cx || {}; return (S.cx[MINE] = S.cx[MINE] || []); }
  function customDeck() { return { id: MINE, name: MINE === "mine" ? "My cards" : "My language cards", sub: "Cards you add yourself", kind: "plain", cards: mineCards() }; }
  function allDecks() { return [...DECKS, customDeck(), ...TODAY.map(todayDeck)]; }
  function shownDecks() { return tab === "all" ? allDecks() : DECKS.filter(d => groupOf(d) === tab).concat([customDeck()]); }
  const langOf = d => ({ ja: "ja-JP", zh: "zh-TW" })[d.lang] || d.lang || "fr-FR";
  function sayIt(text, lang, btn, syl) {
    if (!text) return;
    if (!/^fr/.test(lang) && window.Speak) window.Speak(text, lang, { btn, syl: syl || (btn && btn.dataset.s) });
    else if (window.FR) window.FR.say(text, btn);
  }
  const cid = (d, c) => d.id + "::" + c.id;
  function newPerDay(d) { return d.today ? LP.pace(d.today).words : S.settings[d.id]?.newPerDay ?? (d.id === MINE ? 50 : 20); }

  /* ---------- Today: one queue per language, sized by the daily plan ---------- */
  // Reviews from every deck of that language, then new cards in course order:
  // the sound system first (kana / zhuyin), then words from most to least common, with real-life phrases mixed in.
  const LP = window.LangProg;
  const TNAME = { ja: "Japanese", zh: "Mandarin", fr: "French" }, TNATIVE = { ja: "日本語", zh: "中文", fr: "Français" };
  const ORDER = { ja: [["ja-hira", "ja-kata"], ["ja-n5", "ja-n4", "ja-n3"], "ja-phrases", 3], zh: [["zh-zhuyin"], ["zh-l0", "zh-l1", "zh-l2", "zh-l3"], "zh-phrases", 3], fr: [[], ["fr-words"], "fr-verbs", 5] };
  const TODAY = LP ? ["ja", "zh", "fr"].filter(l => DECKS.some(d => groupOf(d) === l)) : [];
  const todayDeck = l => ({ id: "today-" + l, today: l, group: l, lang: l, name: "Today · " + TNAME[l], sub: "Reviews from every deck, then today's new cards", kind: "today", cards: [] });
  const langDecks = l => DECKS.filter(d => groupOf(d) === l);
  const poolIds = l => [...ORDER[l][0], ...ORDER[l][1], ORDER[l][2]];
  const R = c => c && c._d ? [c._d, c._c] : [deck, c];                 // the real deck + card behind a Today card
  const wrap = (d, c) => ({ _d: d, _c: c, id: d.id + ":" + c.id });
  function todayPool(l) {
    const [first, main, side, every] = ORDER[l], t = today();
    const D = id => DECKS.find(d => d.id === id);
    let count = 0, nextMain = null, nextSide = null, made = 0;
    for (const id of [...first, ...main]) { const d = D(id); if (!d) continue; made += t.n[id] || 0; for (const c of d.cards) if (!S.cards[cid(d, c)]) { count++; if (!nextMain) nextMain = wrap(d, c); } }
    const sd = D(side);
    if (sd) { made += t.n[side] || 0; for (const c of sd.cards) if (!S.cards[cid(sd, c)]) { count++; if (!nextSide) nextSide = wrap(sd, c); } }
    // every (n+1)th new card of the day is a phrase
    const next = nextSide && (!nextMain || (made + 1) % (every + 1) === 0) ? nextSide : nextMain || nextSide;
    return { next, count };
  }
  function todayState(d) {
    const l = d.today, now = Date.now(), end = dayEnd(), t = today();
    let lrn = 0, rev = 0, firstL = null, firstR = null, soon = null;
    langDecks(l).forEach(x => x.cards.forEach(c => {
      const st = S.cards[cid(x, c)]; if (!st) return;
      if (st.s === "learn" || st.s === "relearn") {
        if (st.due <= now) { if (!firstL || st.due < firstL[2].due) firstL = [x, c, st]; }
        else if (st.due <= now + 20 * MIN && (!soon || st.due < soon[2].due)) soon = [x, c, st];
        if (st.due <= now + 20 * MIN) lrn++;
      } else if (st.due <= end) { rev++; if (!firstR || st.due < firstR[2].due) firstR = [x, c, st]; }
    }));
    const cap = Math.max(100, LP.pace(l).words * 8), done = (LP.rec(l) || {}).r || 0;
    const revLeft = Math.min(rev, Math.max(0, cap - done));
    const newToday = poolIds(l).reduce((a, id) => a + (t.n[id] || 0), 0);
    const pool = todayPool(l), newLeft = Math.min(pool.count, Math.max(0, LP.pace(l).words - newToday));
    return { lrn, rev: revLeft, revAll: rev, cap, nw: newLeft, next: pool.next, firstL, firstR, soon, totalNew: pool.count };
  }
  function todayNext(d) {
    const T = todayState(d);
    if (T.firstL) return wrap(T.firstL[0], T.firstL[1]);
    const mixNew = T.nw > 0 && T.next && (!T.rev || sessionN % 5 === 4);    // a new card every fifth card keeps reviews from feeling like a wall
    if (mixNew) return T.next;
    if (T.rev && T.firstR) return wrap(T.firstR[0], T.firstR[1]);
    if (T.nw > 0 && T.next) return T.next;
    return T.soon ? wrap(T.soon[0], T.soon[1]) : null;
  }

  function counts(d) {
    if (d.today) { const T = todayState(d); return { nw: T.nw, lrn: T.lrn, rev: T.rev, totalNew: T.totalNew }; }
    const now = Date.now(), end = dayEnd(), t = today();
    let nw = 0, lrn = 0, rev = 0;
    d.cards.forEach(c => {
      const st = S.cards[cid(d, c)];
      if (!st) nw++;
      else if (st.s === "learn" || st.s === "relearn") { if (st.due <= now + 20 * MIN) lrn++; }
      else if (st.due <= end) rev++;
    });
    const left = Math.max(0, newPerDay(d) - (t.n[d.id] || 0));
    return { nw: Math.min(nw, left), lrn, rev, totalNew: nw };
  }

  /* ---------- scheduling ---------- */
  function preview(st, g) {
    // returns the next state for grade g (1 again, 2 hard, 3 good, 4 easy)
    const now = Date.now();
    st = st ? { ...st } : { s: "new", step: 0, ivl: 0, ease: 2.5, reps: 0, lapses: 0 };
    if (st.s === "new" || st.s === "learn") {
      const steps = LEARN;
      if (g === 1) { st.s = "learn"; st.step = 0; st.due = now + steps[0] * MIN; }
      else if (g === 2) { st.s = "learn"; st.due = now + (st.step === 0 ? (steps[0] + (steps[1] || steps[0])) / 2 : steps[st.step]) * MIN; }
      else if (g === 3) {
        if (st.step + 1 >= steps.length) { st.s = "review"; st.ivl = 1; st.due = now + DAY; }
        else { st.s = "learn"; st.step++; st.due = now + steps[st.step] * MIN; }
      } else { st.s = "review"; st.ivl = 4; st.due = now + 4 * DAY; }
    } else if (st.s === "relearn") {
      if (g === 1) { st.step = 0; st.due = now + RELEARN[0] * MIN; }
      else if (g === 2) { st.due = now + RELEARN[0] * 1.5 * MIN; }
      else { st.s = "review"; if (g === 4) st.ivl += 1; st.due = now + st.ivl * DAY; }
    } else {
      const ivl = st.ivl || 1;
      if (g === 1) { st.lapses++; st.ease = Math.max(1.3, st.ease - 0.2); st.s = "relearn"; st.step = 0; st.ivl = Math.max(1, Math.round(ivl * 0.5)); st.due = now + RELEARN[0] * MIN; }
      else if (g === 2) { st.ease = Math.max(1.3, st.ease - 0.15); st.ivl = Math.max(ivl + 1, Math.round(ivl * 1.2)); }
      else if (g === 3) { st.ivl = Math.max(ivl + 1, Math.round(ivl * st.ease)); }
      else { st.ease += 0.15; st.ivl = Math.max(ivl + 1, Math.round(ivl * st.ease * 1.3)); }
      if (g > 1) st.due = now + st.ivl * DAY;
    }
    st.reps++; return st;
  }
  function human(ms) {
    const m = ms / MIN;
    if (m < 60) return Math.max(1, Math.round(m)) + "m";
    if (m < 1440) return Math.round(m / 60) + "h";
    const d = m / 1440;
    if (d < 30) return Math.round(d) + "d";
    if (d < 365) return (d / 30).toFixed(1).replace(/\.0$/, "") + "mo";
    return (d / 365).toFixed(1).replace(/\.0$/, "") + "y";
  }

  /* ---------- card faces ---------- */
  function faces(d, c) {
    const say = t => `<button type="button" class="fc-say" data-say="${esc(t.replace(/\(.*?\)/g, ""))}" aria-label="Hear it"></button>`;
    if (d.kind === "frword") return { front: `<div class="fc-big" lang="fr">${esc(c.f)}</div><div class="fc-tag">${esc(c.t)}</div>${say(c.f)}`, back: `<div class="fc-ans">${esc(c.b)}</div>`, sayFront: c.f };
    if (d.kind === "frword-rev") return { front: `<div class="fc-big">${esc(c.f)}</div><div class="fc-tag">${esc(c.t)}</div>`, back: `<div class="fc-ans fc-big" lang="fr">${esc(c.b)}</div>${say(c.b)}`, sayBack: c.b };
    if (d.kind === "frverb") {
      const F = window.FR && window.FR.conj ? window.FR.conj(c.v, c.tense) : [];
      const rows = [0, 3, 5].map(i => F[i] || "").filter(Boolean);
      return { front: `<div class="fc-big" lang="fr">${esc(c.v)}</div><div class="fc-tag">${esc(c.tn)} · je, nous, ils</div>`,
        back: `<div class="fc-conj" lang="fr">${rows.map(r => `<div>${esc(r)}</div>`).join("")}</div>${say(rows.join(", "))}`, sayBack: rows.join(", ") };
    }
    const L = langOf(d), cj = L === "ja-JP" ? ' lang="ja"' : ' lang="zh-TW"';
    const one = p => { const w = String(p || "").trim().split(/\s+/); return w.length === 1 && w[0] && window.PY ? window.PY.num(w[0]) : ""; };
    const sb = (t, l = L, syl = "") => `<button type="button" class="fc-say" data-say="${esc(t)}" data-lang="${l}"${syl ? ` data-s="${syl}"` : ""} aria-label="Hear it"></button>`;
    const kata = t => t.replace(/[\u3041-\u3096]/g, ch => String.fromCharCode(ch.charCodeAt(0) + 96));
    const kun = t => esc(t).replace(/\.(.+)$/, '<i>$1</i>');
    if (d.kind === "kana") return { front: `<div class="fc-big fc-cjk"${cj}>${esc(c.k)}</div><div class="fc-tag">How do you read it?</div>`,
      back: `<div class="fc-ans fc-big">${esc(c.r)}</div>${sb(c.k)}`, sayBack: c.k };
    if (d.kind === "ja") return { front: `<div class="fc-big fc-cjk"${cj}>${esc(c.w)}</div><div class="fc-tag">${c.r ? "Reading and meaning?" : "Meaning?"}</div>`,
      back: `${c.r ? `<div class="fc-read"${cj}>${esc(c.r)}</div>` : ""}<div class="fc-ans">${esc(c.m)}</div>${sb(c.r || c.w)}`, sayBack: c.r || c.w };
    if (d.kind === "ja-rev") return { front: `<div class="fc-q">${esc(c.m)}</div><div class="fc-tag">Say it in Japanese</div>`,
      back: `<div class="fc-big fc-cjk"${cj}>${esc(c.w)}</div>${c.r ? `<div class="fc-read"${cj}>${esc(c.r)}</div>` : ""}${sb(c.r || c.w)}`, sayBack: c.r || c.w };
    if (d.kind === "kanji") return { front: `<div class="fc-big fc-kanji fc-cjk"${cj}>${esc(c.k)}</div><div class="fc-tag">Meaning, then readings</div>`,
      back: `<div class="fc-ans">${esc(c.m)}</div><div class="fc-kr"${cj}>${c.on.length ? `<div><b>音</b>${c.on.map(x => esc(kata(x))).join("、")}</div>` : ""}${c.kun.length ? `<div><b>訓</b>${c.kun.map(kun).join("、")}</div>` : ""}</div>
        ${c.ex.length ? `<ul class="fc-ex">${c.ex.map(([w, r, m]) => `<li><span${cj}>${esc(w)}</span> <span class="fc-exr"${cj}>${esc(r)}</span> <small>${esc(m)}</small>${sb(r)}</li>`).join("")}</ul>` : ""}<div class="fc-tag">${c.s} strokes</div>` };
    if (d.kind === "zh") return { front: `<div class="fc-big fc-cjk"${cj}>${esc(c.w)}</div><div class="fc-tag">${esc(c.pos || "")}</div>`,
      back: `<div class="fc-read"><span class="fc-py">${esc(c.p)}</span><span class="fc-zy"${cj}>${esc(c.z)}</span></div><div class="fc-ans">${esc(c.m)}</div>${c.mw ? `<div class="fc-tag"${cj}>量詞 measure word: ${esc(c.mw)}</div>` : ""}${c.alt ? `<div class="fc-tag"${cj}>also ${esc(c.alt)}</div>` : ""}${sb(c.w, L, one(c.p))}`, sayBack: c.w, sylBack: one(c.p) };
    if (d.kind === "zh-rev") return { front: `<div class="fc-q">${esc(c.m)}</div><div class="fc-tag">${esc(c.pos || "")} · say it in Chinese</div>`,
      back: `<div class="fc-big fc-cjk"${cj}>${esc(c.w)}</div><div class="fc-read"><span class="fc-py">${esc(c.p)}</span><span class="fc-zy"${cj}>${esc(c.z)}</span></div>${sb(c.w, L, one(c.p))}`, sayBack: c.w, sylBack: one(c.p) };
    if (d.kind === "zhuyin") return { front: `<div class="fc-big fc-cjk"${cj}>${esc(c.z)}</div><div class="fc-tag">What sound does it make?</div>`,
      back: `<div class="fc-ans fc-big">${esc(c.p)}</div><div class="fc-read"><span${cj}>${esc(c.w)}</span> <span class="fc-py">${esc(c.wp)}</span> · ${esc(c.m)}</div>${sb(c.w, L, one(c.wp))}`, sayBack: c.w, sylBack: one(c.wp) };
    if (d.kind === "phrase") return { front: `<div class="fc-phr fc-cjk"${cj}>${esc(c.s)}</div>${sb(c.s)}<div class="fc-tag">Listen. What does it mean, and when would you say it?</div>`,
      back: `${c.r && c.r !== c.s ? `<div class="fc-read"${cj}>${esc(c.r)}</div>` : ""}<div class="fc-ans">${esc(c.e)}</div>${c.n ? `<div class="fc-note">${esc(c.n)}</div>` : ""}`, sayFront: c.s };
    return { front: `<div class="fc-q">${fmt(c.f)}</div>`, back: `<div class="fc-ans">${fmt(c.b)}</div>` };
  }

  /* ---------- UI ---------- */
  let view = "decks", deck = null, cur = null, shown = false, undo = null, sessionN = 0;

  function streak() {
    let n = 0; const t = new Date(Date.now() - 4 * 3600e3);
    for (; ; ) { const k = t.getFullYear() + "-" + (t.getMonth() + 1) + "-" + t.getDate(); const d = S.days[k]; if (d && (d.r > 0)) { n++; t.setDate(t.getDate() - 1); } else break; }
    return n;
  }
  function renderDecks() {
    view = "decks";
    const t = today(), st = TODAY.includes(tab) ? LP.streak(tab).cur : streak();
    const gs = [...new Set(DECKS.map(groupOf))];
    if (tab !== "all" && !gs.includes(tab)) tab = "all";
    const vis = shownDecks();
    const tomorrow = vis.reduce((a, d) => a + d.cards.filter(c => { const s = S.cards[cid(d, c)]; return s && s.s === "review" && s.due > dayEnd() && s.due <= dayEnd() + DAY; }).length, 0);
    const ids = new Set(vis.map(d => d.id));
    const learned = GROUPS.length ? Object.keys(S.cards).filter(k => ids.has(k.split("::")[0])).length : Object.keys(S.cards).length;
    app.innerHTML = `
      ${gs.length > 1 ? `<div class="srs-tabs" role="tablist">${["all", ...gs].map(g => `<button type="button" role="tab" class="srs-tab${tab === g ? " on" : ""}" aria-selected="${tab === g}" data-tab="${g}">${g === "all" ? "All decks" : esc(GNAME[g] || g)}</button>`).join("")}</div>` : ""}
      ${todayHTML()}
      <div class="srs-stats"><div><b>${t.r}</b><span>reviewed today</span></div><div><b>${st}</b><span>${TODAY.includes(tab) ? `day streak (${TNAME[tab]} goal)` : "day streak"}</span></div><div><b>${learned}</b><span>cards started</span></div><div><b>${tomorrow}</b><span>due tomorrow</span></div></div>
      <div class="srs-table" role="table">
        <div class="srs-row head" role="row"><span>Deck</span><span class="c-n">New</span><span class="c-l">Learn</span><span class="c-r">Due</span><span></span></div>
        ${vis.map(d => { const c = counts(d); return `<div class="srs-row" role="row">
          <button type="button" class="srs-deck" data-open="${d.id}"><b>${esc(d.name)}</b><span>${esc(d.sub)} · ${d.cards.length} cards</span></button>
          <span class="c-n">${c.nw}</span><span class="c-l">${c.lrn}</span><span class="c-r">${c.rev}</span>
          <button type="button" class="srs-gear" data-set="${d.id}" aria-label="Deck options">⋯</button></div>`; }).join("")}
      </div>
      <div class="srs-tools">
        <button type="button" class="srs-btn" data-act="add">+ Add a card</button>
        <button type="button" class="srs-btn" data-act="export">Export progress</button>
        <label class="srs-btn">Import progress<input type="file" accept="application/json" data-act="import" hidden></label>
        <label class="srs-toggle"><input type="checkbox" data-auto${S.settings.autoAudio ? " checked" : ""}> Auto-play audio</label>
      </div>
      <div class="srs-panel" hidden></div>
      <p class="srs-note">Your progress is saved in this browser only. Use <b>Export</b> to back it up or move it to another device, and <b>Import</b> to load it there.</p>`;
  }
  function todayHTML() {
    const ls = TODAY.filter(l => tab === "all" || tab === l); if (!ls.length) return "";
    return `<div class="srs-today">${ls.map(l => { const d = todayDeck(l), T = todayState(d), r = LP.rec(l) || { xp: 0 }, g = LP.goal(l), n = T.rev + T.lrn;
      return `<button type="button" class="st-card${n + T.nw ? "" : " done"}" data-open="${d.id}"><span class="st-l" lang="${l === "zh" ? "zh-TW" : l}">${TNATIVE[l]}</span><b>Today · ${TNAME[l]}</b>
        <span class="st-n">${n + T.nw ? `<i class="c-r">${n}</i> due <i class="c-n">${T.nw}</i> new` : "All caught up"}</span><span class="st-x">${LP.ring(r.xp, g, 22)} ${r.xp}/${g} XP</span><span class="st-go">${n + T.nw ? "Start" : "Open"}</span></button>`; }).join("")}</div>`;
  }
  function panel(html) { const p = app.querySelector(".srs-panel"); p.hidden = false; p.innerHTML = html; p.scrollIntoView({ behavior: reduce() ? "auto" : "smooth", block: "nearest" }); return p; }

  function nextCard() {
    if (deck.today) return todayNext(deck);
    const now = Date.now(), end = dayEnd(), t = today();
    const st = c => S.cards[cid(deck, c)];
    const learning = deck.cards.filter(c => { const s = st(c); return s && (s.s === "learn" || s.s === "relearn") && s.due <= now; }).sort((a, b) => st(a).due - st(b).due);
    if (learning.length) return learning[0];
    const due = deck.cards.filter(c => { const s = st(c); return s && s.s === "review" && s.due <= end; }).sort((a, b) => st(a).due - st(b).due);
    if (due.length) return due[0];
    if ((t.n[deck.id] || 0) < newPerDay(deck)) { const nw = deck.cards.find(c => !st(c)); if (nw) return nw; }
    const soon = deck.cards.filter(c => { const s = st(c); return s && (s.s === "learn" || s.s === "relearn") && s.due <= now + 20 * MIN; }).sort((a, b) => st(a).due - st(b).due);
    return soon[0] || null; // learn ahead
  }
  function renderStudy() {
    view = "study"; shown = false; cur = nextCard();
    const c = counts(deck);
    const head = `<div class="fc-top"><button type="button" class="srs-btn" data-act="back">← Decks</button><b>${esc(deck.name)} <span>${esc(deck.sub)}</span></b>
      <label class="srs-toggle"><input type="checkbox" data-auto${S.settings.autoAudio ? " checked" : ""}> Auto-play audio</label><span class="fc-counts"><i class="c-n">${c.nw}</i><i class="c-l">${c.lrn}</i><i class="c-r">${c.rev}</i></span></div>`;
    if (!cur) {
      const pool = deck.today ? langDecks(deck.today).flatMap(x => x.cards.map(c => S.cards[cid(x, c)])) : deck.cards.map(x => S.cards[cid(deck, x)]);
      const pending = pool.filter(s => s && (s.s === "learn" || s.s === "relearn")).sort((a, b) => a.due - b.due)[0];
      const T = deck.today ? todayState(deck) : null;
      app.innerHTML = head + `<div class="fc-done"><div class="fc-big"${/^ja/.test(langOf(deck)) ? ' lang="ja"' : /^zh/.test(langOf(deck)) ? ' lang="zh-TW"' : ""}>${({ "ja-JP": "お疲れさま！", "zh-TW": "辛苦了！" })[langOf(deck)] || (/^fr/.test(langOf(deck)) && deck.id !== MINE ? "Félicitations !" : "Nice work!")}</div><p>You've finished this deck for now.${sessionN ? ` ${sessionN} card${sessionN > 1 ? "s" : ""} this session.` : ""}</p>
        ${pending ? `<p>Next learning card in about ${human(pending.due - Date.now())}.</p>` : ""}${T ? `${T.revAll > T.rev ? `<p>That's today's ${T.cap} reviews. The other ${T.revAll - T.rev} wait until tomorrow, oldest first.</p>` : ""}${T.nw === 0 && T.totalNew > 0 ? `<p>That's all ${newPerDay(deck)} new cards for today on your ${esc(LP.pace(deck.today).name)} plan. You can change the pace on the <a href="${document.body.dataset.root || ""}languages/index.html#today">Languages page</a>.</p>` : ""}`
          : c.nw === 0 && counts(deck).totalNew > 0 ? `<p>You've hit today's new-card limit (${newPerDay(deck)}). Raise it in the deck options (⋯) if you want more.</p>` : ""}
        <button type="button" class="srs-btn solid" data-act="back">Back to decks</button></div>`;
      return;
    }
    const [rd, rc] = R(cur), F = faces(rd, rc), stt = S.cards[cid(rd, rc)];
    const isNew = !stt;
    app.innerHTML = head + `<div class="fc-stage"><div class="fc${reduce() ? " nomo" : ""}"><div class="fc-face fc-front">${isNew ? '<span class="fc-new">new</span>' : ""}${deck.today ? `<span class="fc-from">${esc(rd.name)}</span>` : ""}${F.front}</div><div class="fc-face fc-back">${F.front}<hr>${F.back}</div></div></div>
      <div class="fc-ctl"><button type="button" class="srs-btn solid fc-show" data-act="show">Show answer <kbd>space</kbd></button></div>
      <div class="fc-help">Keys: <kbd>space</kbd> show / good · <kbd>1</kbd>–<kbd>4</kbd> grade · <kbd>U</kbd> undo${undo ? ' · <button type="button" class="linkbtn" data-act="undo">Undo last</button>' : ""}</div>`;
    if (F.sayFront && S.settings.autoAudio) setTimeout(() => sayIt(F.sayFront, langOf(rd)), 150);
    if (!reduce()) app.querySelector(".fc").animate([{ opacity: 0, transform: "translateY(14px) scale(.98)" }, { opacity: 1, transform: "none" }], { duration: 260, easing: "cubic-bezier(.2,.8,.2,1)" });
  }
  function show() {
    if (shown || !cur) return; shown = true;
    app.querySelector(".fc").classList.add("flip");
    const [rd, rc] = R(cur), st = S.cards[cid(rd, rc)], now = Date.now();
    const lab = ["Again", "Hard", "Good", "Easy"];
    app.querySelector(".fc-ctl").innerHTML = lab.map((l, i) => `<button type="button" class="srs-grade g${i + 1}" data-g="${i + 1}"><span>${human(preview(st, i + 1).due - now)}</span>${l} <kbd>${i + 1}</kbd></button>`).join("");
    const F = faces(rd, rc); if (F.sayBack && S.settings.autoAudio) setTimeout(() => sayIt(F.sayBack, langOf(rd), null, F.sylBack), 250);
  }
  function grade(g) {
    if (!shown || !cur) return;
    const [rd, rc] = R(cur), id = cid(rd, rc), before = S.cards[id], t = today();
    const lg = groupOf(rd), xp = !LP || !TNAME[lg] ? "" : !before ? "word" : before.s === "review" ? "rev" : "";
    undo = { id, before: before ? { ...before } : null, wasNew: !before, deckId: rd.id, lg, xp };
    S.cards[id] = preview(before, g);
    if (!before) t.n[rd.id] = (t.n[rd.id] || 0) + 1;
    t.r++; sessionN++; save();
    if (xp) LP.add(lg, xp);
    renderStudy();
  }
  function doUndo() {
    if (!undo) return; const t = today();
    if (undo.before) S.cards[undo.id] = undo.before; else delete S.cards[undo.id];
    if (undo.wasNew) t.n[undo.deckId] = Math.max(0, (t.n[undo.deckId] || 1) - 1);
    t.r = Math.max(0, t.r - 1); sessionN = Math.max(0, sessionN - 1);
    if (undo.xp) LP.add(undo.lg, undo.xp, -1);
    undo = null; save();
    renderStudy();
  }

  app.addEventListener("click", e => {
    const o = e.target.closest("[data-open]"); if (o) { deck = allDecks().find(d => d.id === o.dataset.open); sessionN = 0; undo = null; renderStudy(); window.scrollTo({ top: app.offsetTop - 90, behavior: reduce() ? "auto" : "smooth" }); return; }
    const gr = e.target.closest("[data-g]"); if (gr) { grade(+gr.dataset.g); return; }
    const sy = e.target.closest("[data-say]"); if (sy) { e.stopPropagation(); sayIt(sy.dataset.say, sy.dataset.lang || (deck ? langOf(deck) : "fr-FR"), sy); return; }
    const tb = e.target.closest("[data-tab]"); if (tb) { tab = tb.dataset.tab; S.settings.tabs = { ...(S.settings.tabs || {}), [MINE]: tab }; save(); renderDecks(); return; }
    const s = e.target.closest("[data-set]");
    if (s) {
      const d = allDecks().find(x => x.id === s.dataset.set);
      const p = panel(`<h3>${esc(d.name)} <span>${esc(d.sub)}</span></h3><label>New cards per day <input type="number" min="0" max="500" class="lab-in" value="${newPerDay(d)}" data-np></label>
        <div class="srs-tools"><button type="button" class="srs-btn solid" data-act="saveset" data-d="${d.id}">Save</button><button type="button" class="srs-btn danger" data-act="resetdeck" data-d="${d.id}">Reset progress for this deck</button></div>`);
      return;
    }
    const a = e.target.closest("[data-act]"); if (!a) { if (view === "study" && e.target.closest(".fc")) shown ? null : show(); return; }
    const act = a.dataset.act;
    if (act === "show") show();
    if (act === "back") { renderDecks(); }
    if (act === "undo") doUndo();
    if (act === "saveset") { const v = Math.max(0, Math.min(500, +app.querySelector("[data-np]").value || 0)); S.settings[a.dataset.d] = { ...(S.settings[a.dataset.d] || {}), newPerDay: v }; save(); renderDecks(); }
    if (act === "resetdeck") { if (confirmReset(a)) { Object.keys(S.cards).forEach(k => { if (k.startsWith(a.dataset.d + "::")) delete S.cards[k]; }); save(); renderDecks(); } }
    if (act === "add") {
      panel(`<h3>Add a card <span>to “${esc(customDeck().name)}”</span></h3><label>Front<textarea class="lab-in" data-front rows="2" placeholder="${MINE === "mine" ? "e.g. la bibliothèque" : "e.g. 好吃 or 美味しい"}"></textarea></label><label>Back<textarea class="lab-in" data-back rows="2" placeholder="e.g. library"></textarea></label>
        <div class="srs-tools"><button type="button" class="srs-btn solid" data-act="savecard">Add card</button><span class="srs-msg"></span></div>
        ${mineCards().length ? `<details class="srs-mine"><summary>Your cards (${mineCards().length})</summary>${mineCards().map((c, i) => `<div class="srs-mc"><span>${esc(c.f)} → ${esc(c.b)}</span><button type="button" class="linkbtn" data-act="delcard" data-i="${i}">delete</button></div>`).join("")}</details>` : ""}`);
    }
    if (act === "savecard") {
      const f = app.querySelector("[data-front]").value.trim(), b = app.querySelector("[data-back]").value.trim();
      if (!f || !b) { app.querySelector(".srs-msg").textContent = "Fill in both sides."; return; }
      mineCards().push({ id: "c" + Date.now().toString(36), f, b }); save();
      app.querySelector("[data-front]").value = ""; app.querySelector("[data-back]").value = "";
      const n = mineCards().length; app.querySelector(".srs-msg").textContent = "Added. " + n + " card" + (n > 1 ? "s" : "") + " in " + customDeck().name + ".";
      app.querySelector("[data-front]").focus();
      const row = app.querySelector(`[data-open="${MINE}"]`); if (row) row.querySelector("span").textContent = `Cards you add yourself · ${n} cards`;
    }
    if (act === "delcard") { const c = mineCards().splice(+a.dataset.i, 1)[0]; if (c) delete S.cards[MINE + "::" + c.id]; save(); renderDecks(); }
    if (act === "export") {
      const blob = new Blob([JSON.stringify(S)], { type: "application/json" });
      const u = URL.createObjectURL(blob), l = document.createElement("a"); l.href = u; l.download = "margin-flashcards-" + dayKey() + ".json"; document.body.appendChild(l); l.click(); l.remove(); setTimeout(() => URL.revokeObjectURL(u), 1000);
    }
  });
  function confirmReset(a) {
    if (a.dataset.sure) return true;
    a.dataset.sure = 1; a.textContent = "Tap again to confirm reset"; return false;
  }
  app.addEventListener("change", e => {
    if (e.target.matches("[data-auto]")) { S.settings.autoAudio = e.target.checked; save(); e.target.blur(); if (!e.target.checked && "speechSynthesis" in window) speechSynthesis.cancel(); return; }
    if (e.target.matches('[data-act="import"]')) {
      const f = e.target.files[0]; if (!f) return;
      f.text().then(t => { const d = JSON.parse(t); if (!d || typeof d.cards !== "object") throw 0; localStorage.setItem(KEY, JSON.stringify(d)); load(); renderDecks(); panel("<p>Progress imported.</p>"); })
        .catch(() => panel("<p>That file isn't a Margin flashcards export.</p>"));
    }
  });
  document.addEventListener("keydown", e => {
    if (view !== "study" || e.target.closest("input,textarea,select")) return;
    if (e.key === " " || e.key === "Enter") { e.preventDefault(); shown ? grade(3) : show(); }
    else if (/^[1-4]$/.test(e.key) && shown) grade(+e.key);
    else if (e.key.toLowerCase() === "u") doUndo();
  });
  renderDecks();
  { const h = location.hash.slice(1), d = h && allDecks().find(x => x.id === h); if (d) { deck = d; renderStudy(); } }
  if (LP) LP.on(() => { if (view === "decks") renderDecks(); });
})();
