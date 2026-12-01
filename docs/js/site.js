"use strict";
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const sleep = ms => new Promise(r => setTimeout(r, ms));
const store = {
  get: k => { try { return localStorage.getItem("isi:" + k); } catch { return null; } },
  set: (k, v) => { try { localStorage.setItem("isi:" + k, v); } catch {} }
};

/* ---------- reveal on scroll + progress + scrollspy ---------- */
(function () {
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
  }), { threshold: .15 });
  $$(".rv, .tree").forEach(el => io.observe(el));

  const bar = $("#progress");
  const onScroll = () => {
    const h = document.documentElement;
    bar.style.width = (h.scrollTop / (h.scrollHeight - h.clientHeight || 1) * 100) + "%";
  };
  addEventListener("scroll", onScroll, { passive: true }); onScroll();

  const links = $$(".side a");
  if (!links.length) return;
  const spy = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) links.forEach(a => a.classList.toggle("on", a.getAttribute("href") === "#" + e.target.id));
  }), { rootMargin: "-30% 0px -60% 0px" });
  $$("section.step").forEach(s => spy.observe(s));
})();

/* ---------- moving packet between nodes (shared) ---------- */
function centerOf(box, node) {
  const b = box.getBoundingClientRect(), n = node.getBoundingClientRect();
  return { x: n.left - b.left + n.width / 2, y: n.top - b.top + 4 }; // sur le bord haut du bloc, pour ne pas cacher son titre
}
async function movePacket(box, packet, name, label, back) {
  const node = $(`[data-node="${name}"]`, box);
  const p = centerOf(box, node);
  packet.classList.toggle("back", !!back);
  if (label !== undefined) packet.textContent = label;
  packet.style.left = p.x + "px"; packet.style.top = p.y + "px";
  $$(".node", box).forEach(n => n.classList.toggle("hot", n === node));
  await sleep(850);
}

/* ---------- scène : le chemin d'une requête ---------- */
$$("[data-scene]").forEach(box => {
  const data = JSON.parse($("script[type='application/json']", box).textContent);
  const S = data.steps, stage = $(".stage", box), pk = $(".pk", box);
  const input = $(".s-input", box), btn = $(".s-btn", box), tbody = $(".s-result tbody", box), res = $(".s-result", box);
  const items = $$(".steps li", box), playBtn = $(".play", box);
  const node = n => $(`[data-node="${n}"]`, box);
  let cur = -1, run = 0, playing = false;
  const spot = n => { const b = stage.getBoundingClientRect(), r = node(n).getBoundingClientRect(); return { x: r.left - b.left + r.width / 2, y: r.top - b.top + 2 }; };
  const put = (n, anim) => { const p = spot(n); if (!anim) pk.style.transition = "none"; pk.style.left = p.x + "px"; pk.style.top = p.y + "px"; if (!anim) { pk.offsetWidth; pk.style.transition = ""; } };
  function showMsg(k) {
    const s = S[k];
    $(".msg-n", box).textContent = k + 1; $(".msg-title", box).textContent = s.title; $(".msg-t", box).textContent = s.text;
    $(".msg-box", box).textContent = s.box; $(".msg-c", box).textContent = s.msg;
    items.forEach((x, j) => { x.classList.toggle("on", j === k); x.classList.toggle("done", j < k); });
    $$("[data-node]", box).forEach(n => n.classList.toggle("lit", n.dataset.node === s.f || n.dataset.node === s.t));
    $$(".db-rows div", box).forEach(d => d.classList.toggle("lit", k === 2 || k === 3));
  }
  function baseState(k) { // état « calme » avant l'étape k
    input.textContent = k >= 1 ? data.sql : ""; input.classList.toggle("typing", false);
    btn.classList.remove("press");
    if (k < 5) { tbody.innerHTML = ""; res.classList.remove("on"); }
  }
  async function step(k, tok) {
    cur = k; const s = S[k];
    baseState(k); showMsg(k);
    pk.textContent = s.tag; pk.classList.toggle("back", [3, 4, 5].includes(k));
    put(s.f, false); pk.classList.add("show");
    if (k === 0) { // on tape la requête puis on clique
      input.classList.add("typing");
      for (const ch of data.sql) { if (tok !== run) return; input.textContent += ch; await sleep(35); }
      input.classList.remove("typing"); await sleep(250); btn.classList.add("press"); await sleep(350);
    } else await sleep(350);
    if (tok !== run) return;
    put(s.t, true); await sleep(1000); if (tok !== run) return;
    if (k === 5) { // le tableau se remplit
      res.classList.add("on"); tbody.innerHTML = "";
      for (const r of data.rows) { tbody.insertAdjacentHTML("beforeend", "<tr class='new'>" + r.map(v => `<td>${v}</td>`).join("") + "</tr>"); await sleep(450); if (tok !== run) return; }
    }
    pk.classList.remove("show");
  }
  async function play() {
    if (playing) { run++; playing = false; playBtn.textContent = "▶ Continuer"; return; }
    playing = true; const tok = ++run; playBtn.textContent = "⏸ Pause";
    for (let k = cur >= S.length - 1 ? 0 : Math.max(cur, 0) + (cur < 0 ? 0 : 1); k < S.length; k++) {
      await step(k, tok); if (tok !== run) return; await sleep(500);
    }
    playing = false; playBtn.textContent = "↻ Rejouer";
  }
  async function jump(k) { run++; playing = false; playBtn.textContent = "▶ Continuer"; const tok = run; await step(k, tok); }
  playBtn.onclick = play;
  $(".next", box).onclick = () => jump(Math.min(cur + 1, S.length - 1));
  $(".prev", box).onclick = () => jump(Math.max(cur - 1, 0));
  items.forEach((li, k) => li.onclick = () => jump(k));
  showMsg(0); items.forEach(x => x.classList.remove("on"));
  new IntersectionObserver((es, o) => { if (es[0].isIntersecting) { o.disconnect(); setTimeout(play, 500); } }, { threshold: .5 }).observe(stage);
});

/* ---------- generic sequences (network) ---------- */
$$(".seqbox").forEach(box => {
  const packet = $(".packet", box), cap = $(".caption", box.closest(".card"));
  let busy = false;
  $$("[data-seq]", box.closest(".card")).forEach(btn => btn.onclick = async () => {
    if (busy) return; busy = true;
    const path = btn.dataset.seq.split(",");
    cap.textContent = btn.dataset.cap;
    packet.classList.add("show");
    const p0 = centerOf(box, $(`[data-node="${path[0]}"]`, box));
    packet.style.transition = "none"; packet.style.left = p0.x + "px"; packet.style.top = p0.y + "px"; packet.offsetWidth; packet.style.transition = "";
    packet.textContent = btn.dataset.tag;
    for (const n of path) await movePacket(box, packet, n);
    await sleep(500); packet.classList.remove("show"); $$(".node", box).forEach(n => n.classList.remove("hot"));
    busy = false;
  });
});

/* ---------- join demo ---------- */
$$(".joindemo").forEach(box => {
  const L = $$("[data-l] tbody tr", box), R = $$("[data-r] tbody tr", box);
  const out = $("[data-out] tbody", box), cap = $(".caption", box);
  const fk = box.dataset.fk, pk = box.dataset.pk;
  let running = false;
  $(".run", box).onclick = async () => {
    if (running) return; running = true;
    out.innerHTML = ""; [...L, ...R].forEach(r => r.classList.remove("hit"));
    for (const l of L) {
      const key = l.dataset.k;
      L.forEach(x => x.classList.remove("hit")); R.forEach(x => x.classList.remove("hit"));
      l.classList.add("hit");
      cap.textContent = `${fk} = ${key} → je cherche la ligne dont ${pk} = ${key}…`;
      await sleep(800);
      const r = R.find(x => x.dataset.k === key);
      if (r) {
        r.classList.add("hit");
        cap.textContent = `Trouvé ! On colle les deux lignes ensemble.`;
        await sleep(700);
        const tr = document.createElement("tr"); tr.className = "new";
        tr.innerHTML = l.dataset.out + r.dataset.out; out.appendChild(tr);
        await sleep(500);
      }
    }
    L.forEach(x => x.classList.remove("hit")); R.forEach(x => x.classList.remove("hit"));
    cap.textContent = "Terminé : une ligne de résultat par couple (clé étrangère = clé primaire).";
    running = false;
  };
});

/* ---------- requirement builder ---------- */
$$(".builder").forEach(box => {
  const prefix = box.dataset.prefix;
  const boxes = $$("input[data-req]", box), lines = $$(".ln", box), out = $(".out", box);
  const msgs = Object.fromEntries(boxes.map(b => [b.dataset.req, b.dataset.msg]));
  function render(changed) {
    const on = new Set(boxes.filter(b => b.checked).map(b => b.dataset.req));
    lines.forEach(l => {
      const ok = l.dataset.req.split(" ").every(r => on.has(r));
      const was = l.classList.contains("ok");
      l.classList.toggle("ok", ok); l.classList.toggle("miss", !ok);
      if (ok && !was && changed) { l.classList.remove("flash"); l.offsetWidth; l.classList.add("flash"); }
    });
    out.innerHTML = "";
    const missing = boxes.filter(b => !b.checked);
    missing.forEach(b => out.insertAdjacentHTML("beforeend", `<span class="e">✖ [${prefix}] ${b.dataset.msg}</span>`));
    if (!missing.length) out.insertAdjacentHTML("beforeend", `<span class="g">✔ [${prefix}] Page conforme : le programme démarre.</span>`);
    else out.insertAdjacentHTML("beforeend", `<span class="w">⚠ [${prefix}] ${missing.length} élément(s) manquant(s) — ${box.dataset.warn || "le programme refuse de démarrer"}.</span>`);
    boxes.forEach(b => store.set(location.pathname + b.dataset.req, b.checked ? "1" : "0"));
  }
  boxes.forEach(b => { b.checked = store.get(location.pathname + b.dataset.req) === "1"; b.onchange = () => render(true); });
  $(".all", box).onclick = () => { boxes.forEach(b => b.checked = true); render(true); };
  $(".none", box).onclick = () => { boxes.forEach(b => b.checked = false); render(false); };
  render(false);
});

/* ---------- defer demo ---------- */
$$(".deferdemo").forEach(box => {
  const tl = $(".timeline", box), cap = $(".caption", box), cb = $("input", box), console_ = $(".out", box);
  let token = 0;
  const seg = (cls, left, w, txt) => {
    const d = document.createElement("div"); d.className = "seg " + cls; d.style.left = left + "%"; d.style.width = w + "%"; d.textContent = txt; tl.appendChild(d); return d;
  };
  async function run() {
    const my = ++token, defer = cb.checked;
    tl.innerHTML = '<div class="cursor"></div>'; console_.innerHTML = "";
    const cur = $(".cursor", tl); cur.style.left = "0%";
    const alive = () => my === token;
    cap.textContent = "Le navigateur lit le <head>…";
    seg("head", 1, 20, "<head>");
    cur.style.transition = "left .9s linear"; cur.style.left = "21%"; await sleep(1000); if (!alive()) return;
    if (!defer) {
      cap.textContent = "Il rencontre le <script> : il l'exécute IMMÉDIATEMENT, avant d'avoir lu le <body>…";
      seg("script", 22, 18, "script.js"); await sleep(900); if (!alive()) return;
      if (box.dataset.mode === "silent") {
        seg("err", 22, 18, "0 formulaire"); console_.insertAdjacentHTML("beforeend", `<span class="g">Exécution du programme javascript</span><span class="w">⚠ document.querySelectorAll('form') → 0 formulaire : aucun écouteur n'est posé. (Aucune erreur affichée !)</span>`);
        cap.textContent = "Le script cherche les formulaires… qui n'existent pas encore. Il n'en trouve aucun, ne dit rien, et ne surveille rien."; await sleep(900); if (!alive()) return;
      } else {
        seg("err", 22, 18, "✖ introuvable"); console_.insertAdjacentHTML("beforeend", `<span class="e">✖ Uncaught TypeError: document.querySelector(…) is null</span>`);
        cap.textContent = "Le script cherche vos balises… qui n'existent pas encore. Erreur !"; await sleep(900); if (!alive()) return;
      }
      cur.style.left = "41%"; seg("body", 42, 45, "<body> (lu trop tard)"); await sleep(1000);
    } else {
      cap.textContent = "Avec defer : le navigateur télécharge le script mais NE L'EXÉCUTE PAS encore.";
      seg("script", 22, 18, "(en attente)").style.opacity = .45; await sleep(1100); if (!alive()) return;
      cur.style.left = "42%"; cap.textContent = "Il lit tout le <body>…"; seg("body", 42, 33, "<body>"); cur.style.left = "76%"; await sleep(1200); if (!alive()) return;
      cap.textContent = "Page entièrement chargée → le script s'exécute enfin, et trouve toutes vos balises ✔";
      seg("ok", 77, 21, "script.js ✔"); console_.insertAdjacentHTML("beforeend", `<span class="g">✔ Script démarré : tous les éléments sont présents.</span>`);
    }
  }
  cb.onchange = run; $(".play", box).onclick = run;
  new IntersectionObserver((es, o) => { if (es[0].isIntersecting) { o.disconnect(); run(); } }, { threshold: .5 }).observe(box);
});

/* ---------- css lab ---------- */
$$(".lab").forEach(box => {
  const mini = $(".mini", box), code = $(".csscode", box);
  const snip = Object.fromEntries($$("input[data-cls]", box).map(i => [i.dataset.cls, i.dataset.css]));
  function upd() {
    const act = $$("input[data-cls]", box).filter(i => i.checked);
    mini.className = "mini " + act.map(i => i.dataset.cls).join(" ");
    code.textContent = act.length ? act.map(i => i.dataset.css).join("\n\n") : "/* Cochez une contrainte pour voir le CSS correspondant */";
  }
  $$("input[data-cls]", box).forEach(i => i.onchange = upd); upd();
});

/* ---------- query demo (concept only) ---------- */
$$(".qdemo").forEach(box => {
  const sel = $("select", box), sql = $(".qsql", box), res = $(".qres", box);
  const opts = JSON.parse($("script[type='application/json']", box).textContent);
  opts.forEach((o, i) => sel.add(new Option(o.label, i)));
  async function show() {
    const o = opts[sel.value];
    sql.textContent = o.sql; res.className = "qres"; res.textContent = "…envoi au serveur…";
    await sleep(600);
    res.className = "qres " + o.kind; res.innerHTML = o.res;
    if (o.kind === "err") res.classList.add("shake");
  }
  sel.onchange = show; show();
});

/* ---------- tabs ---------- */
$$("[data-tabs]").forEach(g => {
  const btns = $$(".tabs button", g), panes = $$(".pane", g);
  btns.forEach((b, i) => b.onclick = () => { btns.forEach((x, j) => x.classList.toggle("on", i === j)); panes.forEach((p, j) => p.classList.toggle("on", i === j)); });
});

/* ---------- persistent checklists ---------- */
$$(".todo-list").forEach(list => {
  const boxes = $$("input", list), bar = $("i", list.previousElementSibling), txt = $(".pc", list.previousElementSibling.previousElementSibling || document);
  const key = (b, i) => location.pathname + "todo" + list.id + i;
  const upd = () => {
    const n = boxes.filter(b => b.checked).length, p = Math.round(n / boxes.length * 100);
    if (bar) bar.style.width = p + "%";
    const t = list.parentElement.querySelector(".pc"); if (t) t.textContent = `${n}/${boxes.length}`;
  };
  boxes.forEach((b, i) => { b.checked = store.get(key(b, i)) === "1"; b.onchange = () => { store.set(key(b, i), b.checked ? "1" : "0"); upd(); }; });
  upd();
});

/* ---------- terminal typing with personal variables ---------- */
const vars = { ssh: store.get("ssh") || "VOTRE_PORT_SSH", http: store.get("http") || "VOTRE_PORT_WEB" };
function subst(s) { return s.replace(/\{(\w+)\}/g, (_, k) => vars[k] || "{" + k + "}"); }
$$(".vars input").forEach(inp => {
  inp.value = store.get(inp.dataset.var) || "";
  inp.oninput = () => { vars[inp.dataset.var] = inp.value.trim() || (inp.dataset.var === "ssh" ? "VOTRE_PORT_SSH" : "VOTRE_PORT_WEB"); store.set(inp.dataset.var, inp.value.trim()); $$(".term").forEach(t => t.render()); };
});
$$(".term").forEach(t => {
  const pre = $("pre", t), raw = t.dataset.lines.split("|");
  let tok = 0;
  t.render = () => { pre.textContent = raw.map(l => subst(l)).join("\n"); };
  async function type() {
    const my = ++tok; pre.textContent = "";
    for (const l of raw) {
      const s = subst(l);
      for (const ch of s) { if (my !== tok) return; pre.textContent += ch; await sleep(l.startsWith("$") ? 28 : 4); }
      pre.textContent += "\n"; await sleep(l.startsWith("$") ? 450 : 80);
    }
  }
  $(".typebtn", t.parentElement).onclick = type; t.render();
});
$$("[data-var-out]").forEach(sp => { sp.render = () => sp.textContent = vars[sp.dataset.varOut]; sp.render(); });
$$(".vars input").forEach(inp => inp.addEventListener("input", () => $$("[data-var-out]").forEach(s => s.render())));

/* ---------- boutons « Copier » ---------- */
$$("button.copy").forEach(b => b.onclick = async () => {
  const src = b.parentElement.querySelector("pre, code");
  try { await navigator.clipboard.writeText(src.textContent); b.textContent = "Copié !"; } catch { b.textContent = "Ctrl+C à la main"; }
  setTimeout(() => b.textContent = "Copier", 1500);
});

/* ---------- subject switch (TP) ---------- */
(function () {
  const bar = $(".subjbar"); if (!bar) return;
  const panes = $$(".subject"), btns = $$("[data-pick]", bar);
  const pick = k => {
    if (!panes.some(p => p.dataset.subject === k)) k = "pokemons";
    panes.forEach(p => p.hidden = p.dataset.subject !== k);
    btns.forEach(b => b.classList.toggle("on", b.dataset.pick === k));
    try { localStorage.setItem("isi:subject", k); } catch (e) {}
    return k;
  };
  const h = location.hash.slice(1);
  const k0 = pick(h.split("-")[0] || (localStorage.getItem("isi:subject") || ""));
  btns.forEach(b => b.addEventListener("click", () => { pick(b.dataset.pick); history.replaceState(null, "", "#" + b.dataset.pick); scrollTo(0, 0); }));
  if (h.includes("-")) { const el = document.getElementById(h); if (el) el.scrollIntoView(); }
})();
