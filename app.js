/* Brooklyn Tech lobby mural — archive behaviour. Data: data/catalog.json */
{
  const WALLS = [
    { name: "North", id: "north-wall", title: "North wall — The Origin", sub: "“The Thinker” above the fireplace, the start and end of the inscription, and the Greek and Egyptian roots on either side." },
    { name: "East", id: "east-wall", title: "East wall — Physical Labor & Mechanical Power", sub: "From pulley and windmill to steam, dams and power plants." },
    { name: "West", id: "west-wall", title: "West wall — Mental Labor & the Hero’s Gallery", sub: "From the medieval scholars through Galileo and Newton to the 19th-century pioneers." },
    { name: "South", id: "south-wall", title: "South wall — Modern Science, Self-Portrait & Quantum Apex", sub: "Clasped hands above the doors, where mind and matter meet." },
  ];
  const CATS = ["Figure", "Equation & Law", "Apparatus", "Inscription", "Hidden Detail", "Philosophy & Text", "Music & Literature"];
  let PHOTOS = [];
  const RIBBON = [["IMG_9295.jpg", "“Thus by the union of mind…” (right of the Thinker)"], ["IMG_9323.jpg", "“…ress of man’s c…”"], ["IMG_9327.jpg", "“…cord of evolu…”"], ["IMG_9387.jpg", "“…hands power o…”"], ["IMG_9391.jpg", "“…within his…”"], ["IMG_9380.jpg", "“towards a m…”"], ["IMG_9381.jpg", "“…ened civ…”"], ["IMG_9293.jpg", "“…ignorance & superstition” (left of the Thinker)"]];
  const FULL = "flattened/", THUMB = "thumbs/";

  const $ = (s) => document.querySelector(s);
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const fold = (s) => String(s).normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();

  let entries = [], byPhoto = {};
  const state = { q: "", wall: null, cats: new Set() };

  /* ---------- lightbox ---------- */
  const lb = $("#lb"), lbImg = $("#lbImg"), lbCap = $("#lbCap"), lbStage = $("#lbStage");
  let set = [], pos = 0;
  function show() {
    const f = set[pos];
    lbStage.classList.remove("zoom");
    lbImg.src = FULL + f;
    const linked = (byPhoto[f] || []).slice(0, 4);
    lbImg.alt = linked.length ? linked.map((e) => e.title).join(", ") : "Mural photograph " + f;
    lbCap.innerHTML = `<strong>${esc(f.replace(".jpg", ""))}</strong> · ${pos + 1} of ${set.length}` +
      (linked.length ? `<small>${linked.map((e) => `<a href="#${esc(e.id)}" data-close>${esc(e.title)}</a>`).join(" · ")}</small>` : "<small>Lobby view</small>");
  }
  function open(list, i) {
    set = list; pos = Math.max(0, i);
    show();
    if (!lb.open) lb.showModal();
  }
  const step = (d) => { pos = (pos + d + set.length) % set.length; show(); };
  $("#lbPrev").addEventListener("click", () => step(-1));
  $("#lbNext").addEventListener("click", () => step(1));
  $("#lbClose").addEventListener("click", () => lb.close());
  lbImg.addEventListener("click", () => lbStage.classList.toggle("zoom"));
  lb.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft") { e.preventDefault(); step(-1); }
    if (e.key === "ArrowRight") { e.preventDefault(); step(1); }
  });
  lbCap.addEventListener("click", (e) => { if (e.target.closest("[data-close]")) lb.close(); });
  let tx = null;
  lbStage.addEventListener("touchstart", (e) => { tx = e.touches[0].clientX; }, { passive: true });
  lbStage.addEventListener("touchend", (e) => {
    if (tx === null || lbStage.classList.contains("zoom")) return;
    const dx = e.changedTouches[0].clientX - tx; tx = null;
    if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1);
  });

  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-open]");
    if (!b) return;
    const group = b.dataset.set ? b.dataset.set.split(",") : PHOTOS;
    open(group, group.indexOf(b.dataset.open));
  });

  /* ---------- static strips ---------- */
  const thumb = (f, alt) => `<img src="${THUMB}${esc(f)}" alt="${esc(alt)}" loading="lazy" width="600" height="450">`;
  const ribbonSet = RIBBON.map((r) => r[0]).join(",");
  $("#ribbonStrip").innerHTML = RIBBON.map(([f, c]) =>
    `<button type="button" data-open="${f}" data-set="${ribbonSet}">${thumb(f, "Inscription detail " + c)}<span>${esc(c)}</span></button>`).join("");
  function gallery() {
    $("#galN").textContent = PHOTOS.length;
    $("#grid").innerHTML = PHOTOS.map((f) =>
      `<button type="button" data-open="${f}" aria-label="Open ${f}">${thumb(f, "Mural photograph " + f)}<span>${f.slice(4, 8)}</span></button>`).join("");
  }

  /* ---------- filters ---------- */
  function pills() {
    const pool = entries.filter((e) => match(e, { wall: true }));
    const wallCount = (w) => entries.filter((e) => e.wall === w && match(e, { wall: true })).length;
    $("#wallPills").innerHTML = WALLS.map((w) =>
      `<button type="button" data-wall="${w.name}" aria-pressed="${state.wall === w.name}">${w.name}<b>${wallCount(w.name)}</b></button>`).join("");
    const catCount = (c) => entries.filter((e) => e.category === c && match(e, { cat: true })).length;
    $("#catPills").innerHTML = CATS.map((c) =>
      `<button type="button" data-cat="${esc(c)}" aria-pressed="${state.cats.has(c)}">${esc(c)}<b>${catCount(c)}</b></button>`).join("");
    document.querySelectorAll(".plan .wall").forEach((g) => g.classList.toggle("on", g.dataset.wall === state.wall));
    return pool;
  }
  function match(e, skip = {}) {
    if (!skip.wall && state.wall && e.wall !== state.wall) return false;
    if (!skip.cat && state.cats.size && !state.cats.has(e.category)) return false;
    if (state.q) {
      const hay = fold([e.title, e.formula_or_text, e.description, e.significance, e.section, e.category, e.wall].join(" "));
      if (!fold(state.q).split(/\s+/).every((t) => hay.includes(t))) return false;
    }
    return true;
  }

  function card(e) {
    const f = e.images[0], n = e.images.length;
    return `<article class="card" id="${esc(e.id)}">
      <div class="ph"><button type="button" data-open="${esc(f)}" data-set="${esc(e.images.join(","))}" aria-label="Open photos of ${esc(e.title)}">${thumb(f, e.title)}<span class="n">${n > 1 ? n + " photos" : "View photo"}</span></button></div>
      <div class="body">
        <div class="meta"><span class="cat">${esc(e.category)}</span><span>${esc(e.wall)} wall · ${esc(e.section)}</span></div>
        <h3>${esc(e.title)}</h3>
        ${e.formula_or_text ? `<div class="formula">${esc(e.formula_or_text)}</div>` : ""}
        <p>${esc(e.description)}</p>
        <p class="sig"><strong>Significance.</strong> ${esc(e.significance)}</p>
        <button type="button" class="link" data-copy="${esc(e.id)}">Copy link to this entry</button>
      </div></article>`;
  }

  function render() {
    pills();
    const shown = entries.filter((e) => match(e));
    $("#count").textContent = shown.length === entries.length
      ? `${entries.length} entries across four walls.`
      : `${shown.length} of ${entries.length} entries match.`;
    const html = WALLS.map((w) => {
      const rows = shown.filter((e) => e.wall === w.name);
      if (!rows.length) return "";
      return `<h2 class="wallhead" id="${w.id}">${esc(w.title)}</h2><p class="meta" style="margin:0">${esc(w.sub)}</p>
        <div class="cards">${rows.map(card).join("")}</div>`;
    }).join("");
    $("#list").innerHTML = html || `<p class="empty">Nothing matches. Clear the search or choose fewer filters.</p>`;
  }

  $("#q").addEventListener("input", (e) => { state.q = e.target.value.trim(); render(); });
  $("#wallPills").addEventListener("click", (e) => {
    const b = e.target.closest("[data-wall]"); if (!b) return;
    setWall(b.dataset.wall);
  });
  $("#catPills").addEventListener("click", (e) => {
    const b = e.target.closest("[data-cat]"); if (!b) return;
    const c = b.dataset.cat;
    state.cats.has(c) ? state.cats.delete(c) : state.cats.add(c);
    render();
  });
  function setWall(w, scroll) {
    state.wall = state.wall === w ? null : w;
    render();
    if (scroll && state.wall) document.getElementById(WALLS.find((x) => x.name === w).id)?.scrollIntoView();
  }
  document.querySelectorAll(".plan .wall").forEach((g) => {
    g.addEventListener("click", () => setWall(g.dataset.wall, true));
    g.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); setWall(g.dataset.wall, true); } });
  });
  $("#list").addEventListener("click", async (e) => {
    const b = e.target.closest("[data-copy]"); if (!b) return;
    const url = location.href.split("#")[0] + "#" + b.dataset.copy;
    history.replaceState(null, "", "#" + b.dataset.copy);
    try { await navigator.clipboard.writeText(url); b.textContent = "Link copied"; }
    catch { b.textContent = "Link: " + url; }
  });

  /* ---------- hash deep links ---------- */
  function route() {
    const h = decodeURIComponent(location.hash.slice(1));
    if (!h) return;
    const wall = WALLS.find((w) => w.id === h);
    const entry = entries.find((e) => e.id === h);
    if ((wall || entry) && (state.q || state.cats.size || (state.wall && state.wall !== (wall?.name || entry.wall)))) {
      state.q = ""; $("#q").value = ""; state.cats.clear(); state.wall = null; render();
    }
    const el = document.getElementById(h);
    if (!el) return;
    requestAnimationFrame(() => el.scrollIntoView({ block: entry ? "center" : "start", behavior: "instant" }));
    if (entry) {
      document.querySelectorAll(".card.hl").forEach((c) => c.classList.remove("hl"));
      el.classList.add("hl");
    }
  }
  addEventListener("hashchange", route);

  /* ---------- nav highlight ---------- */
  const navLinks = [...document.querySelectorAll("nav.top a")];
  const order = ["ribbon", "archive", ...WALLS.map((w) => w.id), "history", "gallery"];
  let ticking = false;
  function watch() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      ticking = false;
      let cur = null;
      for (const id of order) {
        const el = document.getElementById(id);
        if (el && el.getBoundingClientRect().top < innerHeight * 0.4) cur = id;
      }
      navLinks.forEach((a) => a.classList.toggle("on", a.getAttribute("href") === "#" + cur));
    });
  }
  addEventListener("scroll", watch, { passive: true });

  addEventListener("claude:export", (e) => e.detail.setRows("#list", entries.map((x) => ({
    Wall: x.wall, Section: x.section, Category: x.category, Title: x.title,
    "Formula or text": x.formula_or_text, Description: x.description, Significance: x.significance, Photos: x.images.join(", "),
  }))));

  /* ---------- load ---------- */
  $("#count").textContent = "Loading the catalog…";
  fetch("data/catalog.json")
    .then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then((d) => {
      entries = d.entries;
      PHOTOS = d.meta.gallery;
      gallery();
      entries.forEach((e) => e.images.forEach((f) => (byPhoto[f] ||= []).push(e)));
      $("#imgnote").textContent = d.meta.image_note + " Source: " + d.meta.source + ".";
      render();
      route();
      watch();
    })
    .catch(() => { $("#count").textContent = "The catalog could not be loaded. Reload the page to try again."; });
}
