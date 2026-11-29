/* Character trainer: a few new kanji / hanzi a day, taught in sets of four (a short lesson, then a quick check),
   then spaced reviews with three buttons. Reviews are capped each day so a missed day never turns into a wall. */
(function () {
  "use strict";
  const app = document.getElementById("chars"); if (!app) return;
  const LP = window.LangProg;
  const KEY = "margin-chars-v1", DAY = 864e5, SET = 4;
  const IVL = [0, 1, 2, 4, 8, 16, 32, 90, 180];          // days until the next review at stage 1..8
  const root = document.body.dataset.root || "";
  const esc = s => String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  const cjk = s => esc(s).replace(/[⺀-⿟々㐀-䶿一-鿿豈-﫿]/g, '<b class="cj">$&</b>');
  const reduce = () => document.body.classList.contains("no-motion") || matchMedia("(prefers-reduced-motion: reduce)").matches;
  const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const LANG = { ja: { tts: "ja-JP", attr: "ja", name: "Japanese kanji", native: "日本語", done: "お疲れさま！", lv: { 5: "N5", 4: "N4", 3: "N3" } },
                 zh: { tts: "zh-TW", attr: "zh-TW", name: "Mandarin characters", native: "中文", done: "辛苦了！", lv: { 0: "Novice", 1: "Level 1", 2: "Level 2", 3: "Level 3" } } };
  const HINT = { pic: "Picture", idea: "Idea", sound: "Meaning + sound", parts: "Parts" };

  /* ---------- storage ---------- */
  let C;
  function load() { try { C = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { C = {}; } ["ja", "zh"].forEach(l => { C[l] = C[l] || {}; C[l].cards = C[l].cards || {}; C[l].days = C[l].days || {}; }); }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(C)); } catch (e) { } }
  load();
  const dayKey = () => LP.dayKey(), dayEnd = () => LP.dayEnd();
  let lang = /^#(ja|zh)$/.test(location.hash) ? location.hash.slice(1) : (C.tab || "ja");
  const S = () => C[lang];
  const today = () => (S().days[dayKey()] = S().days[dayKey()] || { n: 0, r: 0 });

  /* ---------- data ---------- */
  let LIST = [], BY = new Map();
  function withData(cb) {
    const v = "CHARS_" + lang.toUpperCase();
    const ready = () => { LIST = window[v].list; BY = new Map(LIST.map((x, i) => [x.c, i])); migrate(); cb(); };
    if (window[v]) return ready();
    app.innerHTML = `<p class="ct-loading">Loading characters…</p>`;
    const s = document.createElement("script"); s.src = root + "assets/js/chars-" + lang + ".js";
    s.onload = ready; s.onerror = () => { app.innerHTML = "<p class='ct-loading'>The character list didn't load. Check your connection and refresh.</p>"; };
    document.body.appendChild(s);
  }
  // Kanji you already studied in the old flashcard decks carry over, at a matching stage.
  function migrate() {
    if (lang !== "ja" || S().mig) return;
    let srs = {}; try { srs = (JSON.parse(localStorage.getItem("apogee-srs-v1")) || {}).cards || {}; } catch (e) { }
    LIST.forEach(x => {
      const st = x.o && srs[x.o]; if (!st || S().cards[x.c]) return;
      const iv = st.ivl || 0, s = st.s === "review" ? (iv >= 90 ? 7 : iv >= 32 ? 6 : iv >= 16 ? 5 : iv >= 8 ? 4 : iv >= 4 ? 3 : iv >= 2 ? 2 : 1) : 1;
      S().cards[x.c] = { s, due: st.s === "review" ? st.due : Date.now(), l: st.lapses || 0, t: Date.now() };
    });
    S().mig = 1; save();
  }

  /* ---------- readings ---------- */
  const MARK = ["", "̄", "́", "̌", "̀"];
  const bare = p => p.normalize("NFD").replace(/[̀́̄̌]/g, "").normalize("NFC");
  function retone(b, t) {
    if (t === 5) return b;
    let i = b.search(/[ae]/); if (i < 0) i = b.indexOf("ou");
    if (i < 0) { const m = [...b.matchAll(/[iouü]/g)]; i = m.length ? m[m.length - 1].index : -1; }
    return i < 0 ? b : (b.slice(0, i + 1) + MARK[t] + b.slice(i + 1)).normalize("NFC");
  }
  let SYL = null;
  const sylSet = () => SYL || (SYL = new Set(Object.values(window.CMN_PACKS || {}).flatMap(v => v.split(",").map(x => x.split(":")[0]))));
  const num = p => window.PY ? window.PY.num(p) : "";
  const kun = k => esc(k).replace(/^-|-$/g, "").replace(/\.(.+)$/, "<i>$1</i>");
  const kunPlain = k => k.replace(/^-|-$/g, "").replace(/\.(.+)$/, "($1)");
  const kunSay = k => k.replace(/[.\-]/g, "");
  const jaRead = x => [...x.on.slice(0, 2), ...x.kun.slice(0, 2).map(kunPlain)].join(" · ");
  // split on a separator outside parentheses: "(particle: of, 's; marks description)" stays whole
  const splitTop = (s, sep) => { const out = []; let d = 0, cur = ""; for (const ch of s) { if (ch === "(") d++; if (ch === ")") d = Math.max(0, d - 1); if (ch === sep && !d) { out.push(cur); cur = ""; } else cur += ch; } out.push(cur); return out.map(x => x.trim()).filter(Boolean); };
  function shortM(m) {
    let s = splitTop(m, ";")[0] || m;
    if (s.length > 42) s = splitTop(s, ",").slice(0, 2).join(", ");
    if (s.length > 44) s = s.slice(0, 42).replace(/[\s,;(]+\S*$/, "") + "…";
    const open = (s.match(/\(/g) || []).length - (s.match(/\)/g) || []).length;
    return open > 0 ? s.replace(/…$/, "") + ")".repeat(open) : s;
  }
  function say(x, btn) {
    if (!window.Speak) return;
    if (lang === "zh") window.Speak(x.c, "zh-TW", { btn, syl: num(x.p) });
    else window.Speak(x.kun.length ? kunSay(x.kun[0]) : x.on[0] || x.c, "ja-JP", { btn });
  }
  const sayBtn = (t, l, syl) => `<button type="button" class="fc-say" data-say="${esc(t)}" data-lang="${l}"${syl ? ` data-s="${syl}"` : ""} aria-label="Hear it"></button>`;

  /* ---------- card pieces ---------- */
  function readHTML(x) {
    const A = LANG[lang].attr;
    if (lang === "zh") return `<div class="ct-read"><span class="ct-py">${esc(x.p)}</span><span class="ct-zy" lang="zh-TW">${esc(x.z)}</span><button type="button" class="fc-say" data-me="${esc(x.c)}" aria-label="Hear it"></button></div>`;
    return `<div class="ct-read ct-jr" lang="${A}">${x.on.length ? `<span><b>音</b>${x.on.map(esc).join("、")}</span>` : ""}${x.kun.length ? `<span><b>訓</b>${x.kun.map(kun).join("、")}</span>` : ""}<button type="button" class="fc-say" data-me="${esc(x.c)}" aria-label="Hear it"></button></div>`;
  }
  function exHTML(x, n = 3) {
    const A = LANG[lang].attr;
    if (!x.x.length) return "";
    return `<ul class="ct-ex">${x.x.slice(0, n).map(([w, r, m]) => `<li><span class="w" lang="${A}">${esc(w)}</span><span class="r"${lang === "ja" ? ` lang="ja"` : ""}>${esc(r)}</span><small>${esc(m)}</small>${lang === "zh" ? sayBtn(w, "zh-TW", w.length === 1 ? num(r) : "") : sayBtn(r, "ja-JP")}</li>`).join("")}</ul>`;
  }
  const hintHTML = x => x.h ? `<div class="ct-hint"><span class="ct-ht">${HINT[x.h[0]] || "Hint"}</span><p>${cjk(x.h[1])}</p></div>` : "";
  function meta(x) {
    const bits = [];
    if (lang === "zh" && x.a) bits.push(...x.a.map(([p, w]) => `also <b>${esc(p)}</b> in <span lang="zh-TW">${esc(w)}</span>`));
    if (lang === "ja") bits.push(`${x.s} strokes`);
    bits.push(LANG[lang].lv[x.l] || "");
    return `<div class="ct-meta">${bits.filter(Boolean).join(" · ")}</div>`;
  }
  const lessonCard = x => `<div class="ct-card"><div class="ct-char" lang="${LANG[lang].attr}">${esc(x.c)}</div>${readHTML(x)}<div class="ct-mean">${esc(x.m)}</div>${hintHTML(x)}${exHTML(x)}${meta(x)}</div>`;

  /* ---------- plan numbers ---------- */
  const plan = () => LP.chars(lang);
  const stageOf = c => (S().cards[c] || {}).s || 0;
  const band = s => s === 0 ? 0 : s <= 3 ? 1 : s <= 6 ? 2 : 3;
  const dueList = () => { const now = Date.now(); return LIST.filter(x => { const c = S().cards[x.c]; return c && c.due <= now; }).sort((a, b) => S().cards[a.c].due - S().cards[b.c].due); };
  const nextNew = n => LIST.filter(x => !S().cards[x.c]).slice(0, n);
  const mins = (r, n) => Math.max(1, Math.round((r * 8 + n * 45) / 60));

  /* ---------- views ---------- */
  let view = "home", ses = null;
  function tabs() {
    return `<div class="srs-tabs ct-tabs" role="tablist">${["ja", "zh"].map(l => `<button type="button" role="tab" class="srs-tab${l === lang ? " on" : ""}" aria-selected="${l === lang}" data-lang="${l}"><span lang="${LANG[l].attr}">${LANG[l].native}</span> ${LANG[l].name}</button>`).join("")}</div>`;
  }
  function home() {
    view = "home"; ses = null;
    const p = plan(), pc = LP.pace(lang), s = LP.streak(lang), r = LP.rec(lang) || { xp: 0 }, g = LP.goal(lang);
    const rev = p.revLeft, nw = p.newLeft;
    const groups = [];
    LIST.forEach((x, i) => { let G = groups[groups.length - 1]; if (!G || G.l !== x.l) groups.push(G = { l: x.l, items: [] }); G.items.push([x, i]); });
    const learned = p.started, solid = LIST.filter(x => stageOf(x.c) >= 7).length;
    const more = !p.paused && nw === 0 && rev === 0 && p.total > p.started;
    app.innerHTML = `${tabs()}
      <section class="ct-today">
        <div class="ct-t1">
          <h2>Today</h2>
          ${rev || nw ? `<p class="ct-todo">${[rev ? `<b>${rev}</b> review${rev === 1 ? "" : "s"}` : "", nw ? `<b>${nw}</b> new` : ""].filter(Boolean).join(" <span>·</span> ")}</p><p class="ct-sub">About ${mins(rev, nw)} minute${mins(rev, nw) === 1 ? "" : "s"}. Reviews first, then new characters in sets of ${SET}: a short lesson, then a quick check.</p>`
            : `<p class="ct-todo">All done for today.</p><p class="ct-sub">${p.due > 0 ? `${p.due} more reviews are waiting, but you've hit today's limit of ${p.cap}. They'll be first tomorrow.` : "New reviews show up tomorrow, right around when you'd start to forget."}</p>`}
          ${p.paused ? `<p class="ct-calm">You have ${p.due} reviews waiting, so new characters are paused until you're back under ${p.cap}. Reviews only today: that's how this stays manageable.</p>` : ""}
        </div>
        <div class="ct-t2">
          ${rev || nw ? `<button type="button" class="srs-btn solid ct-go" data-go="all">${rev && nw ? "Start" : rev ? "Start reviews" : "Learn new characters"}</button>` : ""}
          ${rev && nw ? `<button type="button" class="srs-btn" data-go="rev">Reviews only</button><button type="button" class="srs-btn" data-go="new">New only</button>` : ""}
          ${more ? `<button type="button" class="srs-btn" data-go="extra">Learn ${SET} more anyway</button>` : ""}
        </div>
      </section>
      <div class="srs-stats ct-stats">
        <div><b>${learned}</b><span>of ${p.total} learned</span></div>
        <div><b>${solid}</b><span>solid (3+ months)</span></div>
        <div class="ct-streak">${LP.ring(r.xp, g, 40)}<b>${s.cur}</b><span>day streak · ${r.xp}/${g} XP</span></div>
        <div><b>${pc.chars}</b><span>new a day (${esc(pc.name)})</span></div>
      </div>
      <section class="ct-map">
        <div class="ct-maph"><h3>Your characters</h3><span class="ct-leg"><i class="b0"></i>not yet<i class="b1"></i>learning<i class="b2"></i>getting there<i class="b3"></i>solid</span></div>
        <p class="ct-sub">Tap any character to open its card, including ones you haven't reached yet.</p>
        ${groups.map(G => { const k = G.items.filter(([x]) => S().cards[x.c]).length;
          return `<details class="ct-grp"${k < G.items.length && (k > 0 || G === groups[0]) ? " open" : ""}><summary><b>${LANG[lang].lv[G.l]}</b><span>${k} of ${G.items.length}</span><i class="ct-bar"><i style="width:${(100 * k / G.items.length).toFixed(1)}%"></i></i></summary>
            <div class="ct-grid" lang="${LANG[lang].attr}">${G.items.map(([x, i]) => `<button type="button" class="b${band(stageOf(x.c))}" data-peek="${i}" title="${esc(shortM(x.m))}">${esc(x.c)}</button>`).join("")}</div></details>`; }).join("")}
      </section>
      <p class="srs-note">Your plan: <b>${esc(pc.name)}</b>, ${pc.chars} new characters a day and up to ${pc.rc} reviews. Change it on the <a href="index.html#today">Languages page</a>. Progress saves in this browser automatically.</p>
      <dialog class="ct-dlg"><div class="ct-dlgb"></div><button type="button" class="srs-btn" data-close>Close</button></dialog>`;
  }

  function start(kind) {
    const p = plan();
    const rev = kind === "new" || kind === "extra" ? [] : dueList().slice(0, p.revLeft);
    const n = kind === "rev" ? 0 : kind === "extra" ? SET : p.newLeft;
    const items = nextNew(n), sets = [];
    for (let i = 0; i < items.length; i += SET) sets.push(items.slice(i, i + SET));
    ses = { rev, sets, again: new Set(), graded: new Set(), nRev: 0, nNew: 0, total: rev.length + items.length };
    step();
  }
  function top(label) {
    const left = ses.rev.length + ses.sets.reduce((a, s) => a + s.length, 0);
    return `<div class="fc-top"><button type="button" class="srs-btn" data-act="home">← Back</button><b>${label}</b><span class="ct-left">${left} left</span></div>`;
  }
  function step() {
    if (ses.rev.length) return review();
    if (ses.sets.length) { ses.li = 0; return lesson(); }
    done();
  }

  /* reviews */
  let shown = false;
  function review() {
    view = "review"; shown = false;
    const x = ses.rev[0];
    app.innerHTML = top("Review") + `<div class="ct-rev"><div class="ct-card ct-front"><div class="ct-char" lang="${LANG[lang].attr}">${esc(x.c)}</div><div class="fc-tag">Meaning and reading?</div></div></div>
      <div class="fc-ctl"><button type="button" class="srs-btn solid fc-show" data-act="show">Show answer <kbd>space</kbd></button></div>
      <div class="fc-help">Keys: <kbd>space</kbd> show / good · <kbd>1</kbd> again · <kbd>2</kbd> good · <kbd>3</kbd> easy</div>`;
    pop(".ct-front");
  }
  const human = d => d < 1 ? "today" : d === 1 ? "1 day" : d < 30 ? d + " days" : d < 365 ? Math.round(d / 30) + " mo" : Math.round(d / 365) + " yr";
  function show() {
    if (shown || view !== "review") return; shown = true;
    const x = ses.rev[0], st = S().cards[x.c], again = ses.again.has(x.c);
    const card = app.querySelector(".ct-front"); card.classList.add("open");
    card.querySelector(".fc-tag").remove();
    card.insertAdjacentHTML("beforeend", `${readHTML(x)}<div class="ct-mean">${esc(x.m)}</div>${hintHTML(x)}${exHTML(x, 2)}`);
    const good = again ? 1 : IVL[Math.min(8, st.s + 1)], easy = again ? 1 : IVL[Math.min(8, st.s + 2)];
    app.querySelector(".fc-ctl").innerHTML = `<button type="button" class="srs-grade g1" data-g="1"><span>see it again</span>Again <kbd>1</kbd></button>
      <button type="button" class="srs-grade g3" data-g="2"><span>${human(good)}</span>Good <kbd>2</kbd></button>
      <button type="button" class="srs-grade g4" data-g="3"><span>${human(easy)}</span>Easy <kbd>3</kbd></button>`;
    if (lang === "zh") say(x);
    const ctl = app.querySelector(".fc-ctl"), b = ctl.getBoundingClientRect();
    if (b.bottom > innerHeight - 10) window.scrollTo({ top: scrollY + b.bottom - innerHeight + 24, behavior: reduce() ? "auto" : "smooth" });
  }
  function grade(g) {
    if (!shown || view !== "review") return;
    const x = ses.rev.shift(), st = S().cards[x.c], first = !ses.graded.has(x.c);
    if (g === 1) {
      if (!ses.again.has(x.c)) { st.l = (st.l || 0) + 1; st.s = Math.max(1, st.s - 2); }
      ses.again.add(x.c); st.due = Date.now();
      ses.rev.splice(Math.min(3, ses.rev.length), 0, x);       // comes back in a few cards
    } else if (ses.again.has(x.c)) { st.due = dayEnd(); }
    else { st.s = Math.min(8, st.s + (g === 3 ? 2 : 1)); st.due = dayEnd() + (IVL[st.s] - 1) * DAY; }
    if (first) { ses.graded.add(x.c); today().r++; ses.nRev++; }
    save();
    if (first) LP.add(lang, "charrev");
    step();
  }

  /* lessons */
  function lesson() {
    view = "lesson";
    const set = ses.sets[0], x = set[ses.li];
    app.innerHTML = top("New characters") + `<div class="ct-dots" aria-label="Card ${ses.li + 1} of ${set.length}">${set.map((_, i) => `<i class="${i < ses.li ? "d" : i === ses.li ? "c" : ""}"></i>`).join("")}<span>then a quick check</span></div>
      <div class="ct-lesson"><span class="fc-new">new</span>${lessonCard(x)}</div>
      <div class="fc-ctl"><button type="button" class="srs-btn solid fc-show" data-act="next">${ses.li + 1 < set.length ? "Next character" : "Quick check"} <kbd>enter</kbd></button></div>
      <div class="fc-help">Say it out loud, read the hint, then move on. You'll see these again tomorrow.</div>`;
    pop(".ct-lesson");
    if (window.Speak && LP) setTimeout(() => say(x), 200);
  }
  function quizStart() {
    const set = ses.sets[0];
    ses.q = shuffle(set.flatMap(x => [{ x, t: "m" }, { x, t: "r" }])); ses.miss = new Set(); ses.qn = ses.q.length; ses.qok = 0;
    quiz();
  }
  function options(q) {
    if (q.o) return q.o;
    const x = q.x, i = BY.get(x.c);
    const near = shuffle(LIST.filter((y, j) => y.c !== x.c && Math.abs(j - i) < 80));
    const val = q.t === "m" ? y => shortM(y.m) : lang === "zh" ? y => y.p : jaRead;
    const right = val(x), out = [right];
    if (q.t === "r" && lang === "zh") {
      const b = bare(x.p), have = sylSet();
      shuffle([1, 2, 3, 4]).forEach(t => { const v = retone(b, t); if (out.length < 4 && !out.includes(v) && (!have.size || have.has(num(v)))) out.push(v); });
    }
    for (const y of near) { if (out.length >= 4) break; const v = val(y); if (v && !out.includes(v) && !(q.t === "r" && lang === "zh" && bare(v) === bare(right) && out.length < 2)) out.push(v); }
    q.o = shuffle(out); q.a = q.o.indexOf(right); return q.o;
  }
  function quiz() {
    view = "quiz";
    const q = ses.q[0], o = options(q), A = LANG[lang].attr;
    const done = ses.qn - ses.q.length;
    app.innerHTML = top("Quick check") + `<div class="ct-qbar"><i style="width:${(100 * done / ses.qn).toFixed(1)}%"></i></div>
      <div class="ct-quiz"><div class="ct-char sm" lang="${A}">${esc(q.x.c)}</div><p class="ct-qq">${q.t === "m" ? "What does it mean?" : lang === "zh" ? "How do you say it? Watch the tone." : "Which readings go with it?"}</p>
      <div class="ct-opts">${o.map((v, i) => `<button type="button" class="ct-opt" data-o="${i}"${q.t === "r" ? ` lang="${A}"` : ""}><kbd>${i + 1}</kbd>${esc(v)}</button>`).join("")}</div><div class="ct-fb" aria-live="polite"></div></div>`;
    q.done = false; toTop();
  }
  function answer(i) {
    const q = ses.q[0]; if (view !== "quiz" || q.done) return; q.done = true;
    const ok = q.ok = i === q.a, bs = app.querySelectorAll(".ct-opt");
    bs.forEach((b, k) => { b.disabled = true; if (k === q.a) b.classList.add("right"); else if (k === i) b.classList.add("wrong"); });
    if (ok) ses.qok++; else ses.miss.add(q.x.c);
    if (q.t === "r" || !ok) say(q.x);
    app.querySelector(".ct-fb").innerHTML = (ok ? `<b class="ok">Right.</b> ` : `<b class="no">Not quite.</b> It's <b>${esc(q.o[q.a])}</b>. This one comes back at the end of the check. `) +
      `<span class="ct-fbm">${esc(q.x.c)} · ${esc(lang === "zh" ? q.x.p : jaRead(q.x))} · ${esc(shortM(q.x.m))}</span>` +
      `<div class="fc-ctl"><button type="button" class="srs-btn solid" data-act="qnext">Continue <kbd>enter</kbd></button></div>`;
    app.querySelector('[data-act="qnext"]').focus({ preventScroll: true });
  }
  function qnext() {
    const q = ses.q.shift();
    if (!q.ok) ses.q.push({ x: q.x, t: q.t });
    if (ses.q.length) return quiz();
    const set = ses.sets.shift(), now = Date.now();
    set.forEach(x => { S().cards[x.c] = { s: 1, due: dayEnd(), l: ses.miss.has(x.c) ? 1 : 0, t: now }; });
    today().n += set.length; ses.nNew += set.length; save();
    LP.add(lang, "char", set.length);
    view = "setdone";
    app.innerHTML = top("Set learned") + `<div class="fc-done ct-setdone"><div class="ct-setc" lang="${LANG[lang].attr}">${set.map(x => `<span>${esc(x.c)}</span>`).join("")}</div>
      <p>${set.length} new character${set.length > 1 ? "s" : ""} learned. They'll come back tomorrow for a first review.</p>
      <div class="fc-ctl">${ses.sets.length ? `<button type="button" class="srs-btn solid" data-act="cont">Next ${ses.sets[0].length} <kbd>enter</kbd></button><button type="button" class="srs-btn" data-act="home">Stop here</button>` : `<button type="button" class="srs-btn solid" data-act="cont">Finish <kbd>enter</kbd></button>`}</div></div>`;
    toTop();
  }
  function done() {
    view = "done";
    const r = LP.rec(lang) || { xp: 0 }, g = LP.goal(lang), s = LP.streak(lang);
    app.innerHTML = `<div class="fc-done ct-done"><div class="fc-big" lang="${LANG[lang].attr}">${LANG[lang].done}</div>
      <p>${ses.nNew ? `${ses.nNew} new character${ses.nNew > 1 ? "s" : ""}` : ""}${ses.nNew && ses.nRev ? " and " : ""}${ses.nRev ? `${ses.nRev} review${ses.nRev > 1 ? "s" : ""}` : ""}${ses.nNew || ses.nRev ? " done." : "Nothing left for now."}</p>
      <div class="ct-xp">${LP.ring(r.xp, g, 54)}<div><b>${r.xp} / ${g} XP</b><span>${s.met ? `Today's ${LANG[lang].native} goal is done. ${s.cur}-day streak.` : "Finish your flashcards and a lesson chapter to hit today's goal."}</span></div></div>
      <div class="fc-ctl"><button type="button" class="srs-btn solid" data-act="home">Back to characters</button><a class="srs-btn" href="index.html#today">Today's plan</a></div></div>`;
    toTop();
  }
  function toTop() { const y = app.getBoundingClientRect().top; if (y < 70) window.scrollTo({ top: scrollY + y - 90, behavior: "auto" }); }
  function pop(sel) { toTop(); if (reduce()) return; const el = app.querySelector(sel); el && el.animate([{ opacity: 0, transform: "translateY(12px)" }, { opacity: 1, transform: "none" }], { duration: 240, easing: "cubic-bezier(.2,.8,.2,1)" }); }

  /* ---------- events ---------- */
  function setLang(l) { if (l === lang) return; lang = l; C.tab = l; save(); history.replaceState(null, "", "#" + l); withData(home); }
  app.addEventListener("click", e => {
    const t = e.target;
    const lb = t.closest("[data-lang]:not([data-say])"); if (lb && lb.classList.contains("srs-tab")) return setLang(lb.dataset.lang);
    const me = t.closest("[data-me]"); if (me) { e.stopPropagation(); return say(LIST[BY.get(me.dataset.me)], me); }
    const go = t.closest("[data-go]"); if (go) { start(go.dataset.go); window.scrollTo({ top: app.offsetTop - 90, behavior: reduce() ? "auto" : "smooth" }); return; }
    const pk = t.closest("[data-peek]"); if (pk) { const d = app.querySelector(".ct-dlg"), x = LIST[+pk.dataset.peek], st = S().cards[x.c];
      d.querySelector(".ct-dlgb").innerHTML = `${st ? "" : '<span class="fc-new">not learned yet</span>'}${lessonCard(x)}`; d.showModal(); return; }
    if (t.closest("[data-close]")) { t.closest("dialog").close(); return; }
    if (t.matches(".ct-dlg")) { t.close(); return; }
    const g = t.closest("[data-g]"); if (g) return grade(+g.dataset.g);
    const o = t.closest("[data-o]"); if (o) return answer(+o.dataset.o);
    const a = t.closest("[data-act]");
    if (!a) { if (view === "review" && t.closest(".ct-front")) show(); return; }
    const act = a.dataset.act;
    if (act === "home") home();
    else if (act === "show") show();
    else if (act === "next") { ses.li++; ses.li < ses.sets[0].length ? lesson() : quizStart(); }
    else if (act === "qnext") qnext();
    else if (act === "cont") step();
  });
  document.addEventListener("keydown", e => {
    if (e.target.closest("input,textarea,select") || e.metaKey || e.ctrlKey || e.altKey) return;
    const k = e.key;
    if (view === "review") {
      if (k === " " || k === "Enter") { e.preventDefault(); shown ? grade(2) : show(); }
      else if (/^[123]$/.test(k) && shown) grade(+k);
    } else if (view === "lesson" && (k === "Enter" || k === " " || k === "ArrowRight")) { e.preventDefault(); app.querySelector('[data-act="next"]').click(); }
    else if (view === "quiz") {
      const q = ses.q[0];
      if (!q.done && /^[1-4]$/.test(k) && +k <= q.o.length) answer(+k - 1);
      else if (q.done && (k === "Enter" || k === " ")) { e.preventDefault(); qnext(); }
    } else if (view === "setdone" && (k === "Enter" || k === " ")) { e.preventDefault(); step(); }
  });
  window.addEventListener("hashchange", () => { const h = location.hash.slice(1); if (h === "ja" || h === "zh") setLang(h); });
  window.addEventListener("storage", e => { if (e.key === KEY && view === "home") { load(); home(); } });
  LP.on(() => { if (view === "home") home(); });
  withData(home);
})();
