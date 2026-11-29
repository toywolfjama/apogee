/* The "Today" dashboard on the Languages page: streak, goal, checklist, pace and backups for each language. */
(function () {
  "use strict";
  const LP = window.LangProg, box = document.getElementById("today-grid"), saveBox = document.getElementById("td-save");
  if (!LP || !box) return;
  const root = document.body.dataset.root || "";
  const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  const ATTR = { ja: "ja", zh: "zh-TW", fr: "fr" };
  const PACE_NOTE = { relaxed: "a gentle start", steady: "solid progress", fast: "recommended: the quickest pace that stays sustainable", max: "for a sprint, like a summer before a trip" };
  const SHIELD = '<svg viewBox="0 0 14 16" aria-hidden="true"><path d="M7 0l7 2.5V8c0 4-3 6.6-7 8-4-1.4-7-4-7-8V2.5z"/></svg>';
  const fmtN = n => n.toLocaleString();
  const month = d => d.toLocaleDateString(undefined, { month: "long", year: "numeric" });
  const plural = (n, w) => `${fmtN(n)} ${w}${n === 1 ? "" : "s"}`;
  const ago = t => { if (!t) return "never"; const d = Math.floor((Date.now() - t) / 864e5); return d <= 0 ? "today" : d === 1 ? "yesterday" : d + " days ago"; };

  function item(done, href, title, text) {
    return `<li class="${done ? "done" : ""}"><a href="${href}"><span class="ck" aria-hidden="true"></span><b>${title}</b><span>${text}</span></a></li>`;
  }
  function card(l) {
    const s = LP.summary(l), st = s.streak, w = s.words, c = s.chars, L = s.lessons, p = s.pace;
    const wTodo = w.due + w.newLeft, list = [];
    list.push(item(wTodo === 0, `anki.html#today-${l}`, "Flashcards", wTodo ? `${w.due ? plural(w.due, "review") : "No reviews"} · ${w.newLeft ? `${w.newLeft} new` : "no new left today"}` : w.started ? "All caught up" : "Nothing yet"));
    if (c) list.push(item(c.revLeft + c.newLeft === 0, `characters.html#${l}`, l === "ja" ? "Kanji" : "Characters",
      c.revLeft + c.newLeft ? `${c.revLeft ? plural(c.revLeft, "review") : "No reviews"} · ${c.newLeft ? `${c.newLeft} new` : c.paused ? "new paused while you catch up" : "no new left today"}` : "All caught up"));
    if (L.next) list.push(item(s.chNeed === 0, `${root}${L.next.href}`, "Lesson", s.chNeed === 0 ? `Done for today · next up: ${esc(L.next.title)}` : `${esc(L.next.unitTitle.replace(/^Unit (\d+):/, "Unit $1 ·"))}: ${esc(L.next.title)}`));
    else list.push(item(true, `${root}${(L.units[0] || {}).h || ""}`, "Lesson", "Every chapter done"));
    const cal = LP.calendar(l, 28).map(d => `<i class="${d.st}${d.today ? " now" : ""}" title="${d.date.toLocaleDateString(undefined, { month: "short", day: "numeric" })}: ${d.st === "met" ? "goal met" : d.st === "frozen" ? "covered by a shield" : d.xp ? d.xp + " XP" : "no practice"}"></i>`).join("");
    const left = [w.total ? `${fmtN(w.total - w.started)} words` : "", c ? `${fmtN(c.total - c.started)} ${l === "ja" ? "kanji" : "characters"}` : "", `${L.total - L.done} chapters`].filter(Boolean);
    const fin = s.finishDays <= 0 ? "You've started every word, character and chapter in this course. Keep reviewing to lock it in." :
      `About ${s.minutes} minutes a day. At this pace you'll have learned the rest (${left.join(", ")}) by around <b>${month(s.finish)}</b>.`;
    return `<article class="td-card" data-l="${l}">
      <header><span class="td-nat" lang="${ATTR[l]}">${LP.NATIVE[l]}</span><b>${LP.NAME[l]}</b>
        <span class="td-st${st.met ? " lit" : st.atRisk ? " risk" : ""}" title="Best: ${st.best} days">${LP.FLAME}<b>${st.cur}</b><small>day${st.cur === 1 ? "" : "s"}</small></span>
        ${st.shields ? `<span class="td-sh" title="${st.shields} streak shield${st.shields > 1 ? "s" : ""}: each covers one missed day">${SHIELD.repeat(st.shields)}</span>` : ""}</header>
      <div class="td-goal">${LP.ring(s.xp, s.goal, 64)}<div><b>${s.xp} <span>/ ${s.goal} XP</span></b><span>${st.met ? "Goal done. See you tomorrow." : st.atRisk ? `Hit the goal today to keep your ${st.cur}-day streak.` : s.xp ? "Keep going." : "Today's goal"}</span></div></div>
      <ul class="td-list">${list.join("")}</ul>
      <div class="td-cal" aria-label="Last four weeks">${cal}</div>
      <div class="td-pace" role="group" aria-label="${LP.NAME[l]} pace">${LP.PACES.map(x => `<button type="button" data-pace="${x.id}" aria-pressed="${x.id === p.id}"${x.rec ? ' class="rec"' : ""}><b>${x.name}</b><small>${LP.minutes(l, x)} min</small></button>`).join("")}</div>
      <p class="td-fin"><b>${p.name}</b>: ${p.words} new words${l === "fr" ? "" : `, ${p.chars} new ${l === "ja" ? "kanji" : "characters"}`} and ${p.ch < 1 ? "a lesson chapter every other day" : p.ch === 1 ? "one lesson chapter" : p.ch + " lesson chapters"} a day, ${PACE_NOTE[p.id]}. ${fin}</p>
    </article>`;
  }
  function saveRow() {
    if (!saveBox) return;
    saveBox.innerHTML = `<div class="td-sv"><b>Progress saves automatically</b> in this browser: flashcards, characters, lessons and streaks, with no account. Download a backup to keep a copy or to move to another device. Last backup: ${ago(LP.lastBackup)}.<span class="td-pst"></span></div>
      <div class="td-btns"><button type="button" class="lang-btn" data-bk>Download backup</button><label class="lang-btn">Restore a backup<input type="file" accept="application/json,.json" data-rs hidden></label></div><p class="td-msg" role="status"></p>`;
    if (navigator.storage && navigator.storage.persisted) navigator.storage.persisted().then(ok => { const el = saveBox.querySelector(".td-pst"); if (el && ok) el.textContent = " This browser has marked it as storage to keep."; }).catch(() => { });
  }
  function render() { box.innerHTML = LP.LANGS.map(card).join(""); }
  box.addEventListener("click", e => { const b = e.target.closest("[data-pace]"); if (b) LP.setPace(b.closest("[data-l]").dataset.l, b.dataset.pace); });
  if (saveBox) {
    saveBox.addEventListener("click", e => { if (e.target.closest("[data-bk]")) LP.backup(); });
    saveBox.addEventListener("change", e => {
      if (!e.target.matches("[data-rs]")) return;
      const f = e.target.files[0]; if (!f) return;
      LP.restore(f).then(() => { saveRow(); render(); saveBox.querySelector(".td-msg").textContent = "Backup restored."; })
        .catch(() => { saveBox.querySelector(".td-msg").textContent = "That file isn't a Margin backup. Pick the .json file you downloaded with Download backup."; });
    });
  }
  LP.on(() => { render(); saveRow(); });
  render(); saveRow();
  if (LP.hasData()) LP.persist();
})();
