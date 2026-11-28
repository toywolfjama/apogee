/* Language pages: reading-aid toggles, speech, conversation player, kana drill, tone trainer. */
(function () {
  "use strict";
  const body = document.body, COURSE = body.dataset.course || "", JA = COURSE === "japanese", ZH = COURSE === "chinese";
  const KEY = "margin-lang-ui";
  let UI = {}; try { UI = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(UI)); } catch (e) { } };
  const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

  /* ---------- speech ---------- */
  let voices = [];
  const loadVoices = () => { voices = "speechSynthesis" in window ? speechSynthesis.getVoices() : []; };
  if ("speechSynthesis" in window) { loadVoices(); speechSynthesis.onvoiceschanged = loadVoices; }
  function pickVoice(lang) {
    const L = lang.toLowerCase(), pre = L.split("-")[0];
    const exact = voices.filter(v => v.lang.toLowerCase().replace("_", "-") === L);
    const near = voices.filter(v => v.lang.toLowerCase().startsWith(pre));
    const pool = exact.length ? exact : L === "zh-tw" ? near.filter(v => /tw|taiwan|hant/i.test(v.lang + v.name)).concat(near) : near;
    return pool.find(v => /google|natural|premium|enhanced/i.test(v.name)) || pool[0] || null;
  }
  function speak(text, lang, opt = {}) {
    if (!("speechSynthesis" in window) || !text) { opt.onend && opt.onend(); return false; }
    if (!opt.queue) speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(text); u.lang = lang;
    const v = pickVoice(lang); if (v) u.voice = v;
    u.rate = (UI.slow ? .7 : .95) * (opt.rate || 1); u.pitch = opt.pitch || 1;
    if (opt.btn) { opt.btn.classList.add("on"); u.onend = u.onerror = () => { opt.btn.classList.remove("on"); opt.onend && opt.onend(); }; }
    else if (opt.onend) u.onend = u.onerror = opt.onend;
    speechSynthesis.speak(u); return true;
  }
  window.Speak = speak;
  const LANG = JA ? "ja-JP" : "zh-TW";

  /* ---------- toggle bar ---------- */
  if (JA || ZH) {
    if (UI.furi === undefined) UI.furi = true; if (UI.en === undefined) UI.en = true; if (UI.py === undefined) UI.py = true; if (UI.zy === undefined) UI.zy = false;
    const bar = document.createElement("div"); bar.className = "lang-bar";
    const opts = JA ? [["furi", "ふりがな Furigana"], ["en", "English"], ["slow", "Slow audio"]] : [["py", "Pinyin"], ["zy", "ㄅㄆㄇ Zhuyin"], ["en", "English"], ["slow", "Slow audio"]];
    bar.innerHTML = `<span class="lb-l">Reading aids</span>${opts.map(([k, l]) => `<button type="button" class="lb-t" data-k="${k}" aria-pressed="false">${l}</button>`).join("")}<span class="lb-v"></span>`;
    const hero = document.querySelector(".hero"); hero && hero.after(bar);
    const apply = () => {
      body.classList.toggle("no-furi", !UI.furi); body.classList.toggle("no-en", !UI.en);
      body.classList.toggle("show-py", !!UI.py && !UI.zy); body.classList.toggle("show-zy", !!UI.zy); body.classList.toggle("show-both", !!UI.py && !!UI.zy);
      bar.querySelectorAll(".lb-t").forEach(b => { const on = !!UI[b.dataset.k]; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); });
    };
    bar.addEventListener("click", e => { const b = e.target.closest(".lb-t"); if (!b) return; UI[b.dataset.k] = !UI[b.dataset.k]; save(); apply(); });
    apply();
    setTimeout(() => { loadVoices(); if ("speechSynthesis" in window && !pickVoice(LANG)) bar.querySelector(".lb-v").textContent = `No ${JA ? "Japanese" : "Chinese"} voice installed, so audio is off (add one in system settings).`; }, 1500);
  }


  /* ---------- hero art: a JR-style station sign / night-market signboards ---------- */
  (function heroArt() {
    const hero = document.querySelector(".hero"); if (!hero || !(JA || ZH) || hero.querySelector(".lang-art")) return;
    const a = document.createElement("div"); a.className = "grid-art lang-art"; a.setAttribute("aria-hidden", "true");
    if (JA) a.innerHTML = `<svg viewBox="0 0 320 250">
      <rect x="6" y="6" width="308" height="160" rx="10" fill="#fff" stroke="#CBD5E1" stroke-width="2"/>
      <text x="160" y="40" text-anchor="middle" font-family="Noto Sans JP,sans-serif" font-size="17" font-weight="700" fill="#1E293B">渋谷</text>
      <text x="160" y="88" text-anchor="middle" font-family="Noto Sans JP,sans-serif" font-size="44" font-weight="700" fill="#0F172A">しぶや</text>
      <text x="160" y="112" text-anchor="middle" font-family="Plus Jakarta Sans,sans-serif" font-size="15" font-weight="600" fill="#334155">Shibuya</text>
      <rect x="6" y="124" width="308" height="20" fill="#7AC143"/><rect x="146" y="120" width="28" height="28" rx="5" fill="#fff" stroke="#3F7D20" stroke-width="3"/>
      <text x="160" y="139" text-anchor="middle" font-family="JetBrains Mono,monospace" font-size="9" font-weight="800" fill="#1E293B">JY20</text>
      <path d="M22 134l10-7v14z" fill="#fff"/><path d="M298 134l-10-7v14z" fill="#fff"/>
      <text x="40" y="160" font-family="Noto Sans JP,sans-serif" font-size="12" font-weight="600" fill="#334155">はらじゅく</text>
      <text x="280" y="160" text-anchor="end" font-family="Noto Sans JP,sans-serif" font-size="12" font-weight="600" fill="#334155">えびす</text>
      <rect x="20" y="182" width="280" height="56" rx="8" fill="#111827"/><rect x="28" y="190" width="264" height="40" rx="4" fill="#0B0F19"/>
      <g class="led" font-family="Noto Sans JP,sans-serif" font-size="17" font-weight="700" fill="#FB923C">
        <text x="160" y="216" text-anchor="middle">次は　原宿</text>
        <text x="160" y="216" text-anchor="middle" font-family="Plus Jakarta Sans,sans-serif">Next: Harajuku</text>
        <text x="160" y="216" text-anchor="middle">ドアが閉まります</text>
        <text x="160" y="216" text-anchor="middle" font-family="Plus Jakarta Sans,sans-serif">Doors closing</text></g></svg>`;
    else {
      const bulbs = Array.from({ length: 15 }, (_, i) => { const x = 14 + i * 21, y = 18 + Math.sin(i / 14 * Math.PI) * 14; return `<circle class="bulb" cx="${x}" cy="${y}" r="4" style="animation-delay:${(i % 5) * .3}s"/>`; }).join("");
      const sign = (x, y, h, bg, fg, txt, cls) => `<g class="${cls || ""}"><rect x="${x}" y="${y}" width="46" height="${h}" rx="6" fill="${bg}" stroke="rgba(0,0,0,.25)" stroke-width="2"/>` +
        [...txt].map((c, i) => `<text x="${x + 23}" y="${y + 34 + i * 36}" text-anchor="middle" font-family="Noto Sans TC,sans-serif" font-size="28" font-weight="700" fill="${fg}">${c}</text>`).join("") + `</g>`;
      a.innerHTML = `<svg viewBox="0 0 320 250"><defs><linearGradient id="nm-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A0E1A"/><stop offset="1" stop-color="#5B0E14"/></linearGradient></defs>
        <rect width="320" height="250" rx="14" fill="url(#nm-sky)"/>
        <path d="M0 14 Q160 46 320 14" stroke="#1F2937" stroke-width="2" fill="none"/>${bulbs}
        ${sign(26, 44, 156, "#B91C1C", "#FDE68A", "珍珠奶茶")}${sign(92, 58, 120, "#F59E0B", "#7F1D1D", "滷肉飯")}${sign(158, 50, 84, "#0F766E", "#FCE7F3", "雞排", "neon")}
        <g transform="translate(218 70)"><rect width="92" height="62" rx="12" fill="#fff"/><path d="M18 62l-6 14 18-14z" fill="#fff"/>
        <text x="46" y="27" text-anchor="middle" font-family="Noto Sans TC,sans-serif" font-size="14" font-weight="700" fill="#111827">老闆，</text>
        <text x="46" y="48" text-anchor="middle" font-family="Noto Sans TC,sans-serif" font-size="14" font-weight="700" fill="#B91C1C">一份雞排！</text></g>
        <rect x="0" y="214" width="320" height="36" fill="#1F2937"/><text x="16" y="238" font-family="Noto Sans TC,sans-serif" font-size="13" fill="#FBBF24">ㄌㄠˇ ㄅㄢˇ · lǎobǎn · boss</text></svg>`;
    }
    hero.appendChild(a);
  })();

  /* ---------- clicks ---------- */
  let playing = null;
  document.addEventListener("click", e => {
    const s = e.target.closest("[data-say]");
    if (s && !e.target.closest(".srs-wrap")) { e.preventDefault(); stopConv(); speak(s.dataset.say, s.dataset.lang || LANG, { btn: s }); return; }
    const p = e.target.closest(".dl-play"); if (p) { const sc = p.closest(".scene"); playing === sc ? stopConv() : playConv(sc, p); return; }
    const en = e.target.closest(".dl-en"); if (en && body.classList.contains("no-en")) en.classList.toggle("peek");
  });
  function stopConv() { if (!playing) return; "speechSynthesis" in window && speechSynthesis.cancel(); playing.querySelectorAll(".dl-line").forEach(l => l.classList.remove("now")); const b = playing.querySelector(".dl-play"); if (b) b.textContent = "▶ Play the conversation"; playing = null; }
  function playConv(sc, btn) {
    stopConv(); playing = sc; btn.textContent = "■ Stop";
    const lines = [...sc.querySelectorAll(".dl-line")], who = [...new Set(lines.map(l => l.dataset.who))];
    let i = 0;
    const next = () => {
      if (playing !== sc) return; lines.forEach(l => l.classList.remove("now"));
      if (i >= lines.length) { stopConv(); return; }
      const l = lines[i++]; l.classList.add("now"); l.scrollIntoView({ block: "nearest", behavior: "smooth" });
      const k = who.indexOf(l.dataset.who);
      const ok = speak(l.querySelector("[data-say]").dataset.say, LANG, { queue: false, pitch: [1, 1.25, .85, 1.1][k % 4], rate: [1, 1.03, .97, 1][k % 4], onend: () => setTimeout(next, 350) });
      if (!ok) setTimeout(next, 1200);
    };
    next();
  }

  /* ---------- kana drill ---------- */
  document.querySelectorAll(".kdrill").forEach(el => {
    const pool = JSON.parse(el.dataset.pool), DL = el.dataset.lang || "ja-JP", say = t => speak(el.dataset.say === "0" ? "" : t, DL); let cur, right = 0, tries = 0, streak = 0, best = 0, wrong = {};
    el.innerHTML = `<div class="kd-top"><span>${el.dataset.prompt || "Type the romaji, then press Enter"}</span><span class="kd-score"></span></div><div class="kd-card" lang="${DL === "zh-TW" ? "zh-TW" : "ja"}"></div>
      <div class="mg-ctl"><input class="ws-ans kd-in" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="${el.dataset.ph || "e.g. ka"}"><button type="button" class="mg-b solid kd-go">Check</button><button type="button" class="mg-b kd-skip">Show me</button></div><div class="kd-fb"></div>`;
    const card = el.querySelector(".kd-card"), inp = el.querySelector(".kd-in"), fb = el.querySelector(".kd-fb"), sc = el.querySelector(".kd-score");
    const nextQ = () => { const weighted = pool.flatMap(p => Array(1 + (wrong[p[0]] || 0) * 2).fill(p)); let c; do { c = weighted[Math.floor(Math.random() * weighted.length)]; } while (cur && c[0] === cur[0] && pool.length > 1); cur = c; card.textContent = cur[0]; card.classList.remove("ok", "no"); inp.value = ""; inp.focus({ preventScroll: true }); };
    const score = () => sc.textContent = `${right}/${tries} correct · streak ${streak} · best ${best}`;
    const check = () => {
      const v = inp.value.trim().toLowerCase(); if (!v) return; tries++;
      const ok = cur[1].toLowerCase().split(/\s*[\/(),]\s*/).filter(Boolean).includes(v) || v === cur[1].toLowerCase();
      if (ok) { right++; streak++; best = Math.max(best, streak); wrong[cur[0]] = Math.max(0, (wrong[cur[0]] || 0) - 1); card.classList.add("ok"); fb.textContent = "✓"; say(cur[0]); setTimeout(nextQ, 450); }
      else { streak = 0; wrong[cur[0]] = (wrong[cur[0]] || 0) + 1; card.classList.add("no"); fb.innerHTML = `${esc(cur[0])} = <b>${esc(cur[1])}</b>`; say(cur[0]); setTimeout(nextQ, 1300); }
      score();
    };
    el.querySelector(".kd-go").onclick = check; inp.onkeydown = e => { if (e.key === "Enter") check(); };
    el.querySelector(".kd-skip").onclick = () => { streak = 0; wrong[cur[0]] = (wrong[cur[0]] || 0) + 1; fb.innerHTML = `${esc(cur[0])} = <b>${esc(cur[1])}</b>`; say(cur[0]); score(); setTimeout(nextQ, 1100); };
    score(); nextQ(); inp.blur();
  });

  /* ---------- tone trainer ---------- */
  document.querySelectorAll(".tonegame").forEach(el => {
    const sets = JSON.parse(el.dataset.sets); let cur, right = 0, n = 0;
    el.innerHTML = `<div class="kd-top"><span>Listen, then pick the tone</span><span class="kd-score"></span></div><div class="tg-play"><button type="button" class="mg-b solid tg-say">🔊 Play</button><span class="tg-hint"></span></div>
      <div class="tg-opts">${[1, 2, 3, 4].map(t => `<button type="button" class="ws-opt tg-o" data-t="${t}">Tone ${t} <small>${["ˉ high", "ˊ rising", "ˇ dipping", "ˋ falling"][t - 1]}</small></button>`).join("")}</div><div class="kd-fb"></div>`;
    const sc = el.querySelector(".kd-score"), fb = el.querySelector(".kd-fb"), hint = el.querySelector(".tg-hint");
    const nextQ = () => { const s = sets[Math.floor(Math.random() * sets.length)], t = 1 + Math.floor(Math.random() * 4); cur = { ch: s[t], t, set: s }; hint.textContent = ""; el.querySelectorAll(".tg-o").forEach(b => b.classList.remove("ok", "no")); speak(cur.ch, "zh-TW"); };
    el.querySelector(".tg-say").onclick = () => { if (!cur) nextQ(); else speak(cur.ch, "zh-TW"); };
    el.addEventListener("click", e => { const b = e.target.closest(".tg-o"); if (!b || !cur) return; n++; const ok = +b.dataset.t === cur.t; if (ok) right++;
      b.classList.add(ok ? "ok" : "no"); el.querySelector(`.tg-o[data-t="${cur.t}"]`).classList.add("ok");
      fb.innerHTML = `${ok ? "✓" : "✗"} <span lang="zh-TW">${esc(cur.ch)}</span> ${esc(cur.set[0].split(" ")[cur.t - 1] || "")} — tone ${cur.t}`; sc.textContent = `${right}/${n}`; setTimeout(nextQ, 1400); });
  });
})();
