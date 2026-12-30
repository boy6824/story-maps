const $ = id => document.getElementById(id);
const { page, titles, lines, story, release } = JSON.parse($("data").textContent);
const IMAGE = "https://image.tmdb.org/t/p/";
const map = document.querySelector(".map"), view = document.querySelector(".view");
const calm = matchMedia("(prefers-reduced-motion: reduce)");
const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
const remember = (key, value) => { try { if (value === undefined) return localStorage.getItem(key); localStorage.setItem(key, value); } catch { return null; } };

const info = $("info"), seq = $("seq");
const chip = (className, text, [back, ink], title = "") => { const b = el("b", { className, textContent: text, title }); [b.style.background, b.style.color] = [back, ink]; return b; };
let order = "story";
const inOrder = line => (order === "story" ? story : release).filter(id => line.titles.includes(id));

// ---- Posters: the simple artwork sits underneath, so it shows if an image is missing.
let simple = new URLSearchParams(location.search).get("posters") === "simple" || remember("posters") === "simple";
const imageOf = (id, size) => titles[id].poster.startsWith("https") ? titles[id].poster : IMAGE + size + titles[id].poster;
const phone = matchMedia("(hover:none)").matches;
const small = id => phone ? imageOf(id, "w342").replace("original_untouched", "medium_landscape") : imageOf(id, "w500");
function sharpen() {                                        // on a phone, load bigger images for the cards on screen, only when the small ones would look blurry
  if (!phone || simple) return;
  const v = view.getBoundingClientRect();
  for (const img of map.querySelectorAll(".frame img:not(.sharp)")) {
    const r = img.getBoundingClientRect();
    if (r.right < v.left || r.left > v.right || r.bottom < v.top || r.top > v.bottom || !img.naturalWidth || r.width * devicePixelRatio < img.naturalWidth * 1.4) continue;
    img.classList.add("sharp");
    const src = imageOf(img.closest(".card").dataset.id, "w500"), next = el("img", { src });
    next.decode().then(() => { img.src = src; }, () => {});
  }
}
function picture(id, size) {
  const art = $("c-" + id).querySelector(".art").cloneNode(true);
  art.setAttribute("preserveAspectRatio", "xMidYMid slice");
  if (simple || !titles[id].poster) return [art];
  const img = el("img", { alt: "", src: imageOf(id, size) });
  img.onerror = () => img.remove();
  return [art, img];
}
function setStyle() {
  document.body.classList.toggle("simple", simple);
  $("style").textContent = page.plain === "game" ? (simple ? "Box art" : "Simple art") : simple ? "Real posters" : "Simple posters";
  if (simple) return;
  for (const card of document.querySelectorAll(".card")) {
    const { poster } = titles[card.dataset.id], frame = card.querySelector(".frame");
    if (!poster || frame.querySelector("img")) continue;
    const img = el("img", { alt: "", decoding: "async", src: small(card.dataset.id) });
    img.onload = () => frame.classList.add("has");           // the artwork underneath is no longer drawn
    img.onerror = () => { img.remove(); frame.classList.remove("has"); console.warn("No poster image for", card.dataset.id); };
    frame.append(img);
  }
}
$("style").onclick = () => { simple = !simple; remember("posters", simple ? "simple" : "real"); setStyle(); };
setStyle();

// ---- Rating colors: one switch for IMDb, one for Metacritic.
for (const id of ["c-imdb", "c-mc"].filter($)) {
  let on = remember(id) !== "off";
  const set = () => { document.body.classList.toggle("plain-" + id, !on); $(id).setAttribute("aria-pressed", on); };
  $(id).onclick = () => { on = !on; remember(id, on ? "on" : "off"); set(); };
  set();
}

// ---- Highlighting: click a line, a name in the key, a group or Main story to keep it lit.
const pin = id => id && map.dataset.pin !== id ? map.dataset.pin = id : delete map.dataset.pin;
let touch = false, finger = { x: 0, y: 0 };
addEventListener("touchstart", e => { finger = { x: e.touches[0].clientX, y: e.touches[0].clientY }; }, { capture: true, passive: true });
addEventListener("pointerdown", e => { touch = e.pointerType === "touch"; if (!e.target.closest("#choose")) $("choose").hidden = true; }, true);
map.addEventListener("click", e => {
  if (e.target.closest("a")) return;
  const card = e.target.closest(".card"), label = e.target.closest(".ky,.lb,.ph,.lg");
  if (!touch) return card ? select(card.dataset.id, e.target.closest(".cap,.mc,.rt")) : pin(e.target.closest("[data-l]")?.dataset.l);
  const { x, y } = finger;                                  // phones move a tap onto the closest button, so use the real spot
  const on = box => { const r = box.getBoundingClientRect(); return x >= r.left && x <= r.right && y >= r.top && y <= r.bottom; };
  if (card && [...card.children].some(on)) return select(card.dataset.id, [...card.querySelectorAll(".cap,.mc,.rt")].some(on));
  if (label && on(label)) return pin(label.dataset.l);
  const near = linesNear(x, y);
  if (!near.length && card) return openInfo(card.dataset.id);
  near.length > 1 ? choose(near, x, y) : pin(near[0]?.id);
});

// Some posters open their own timeline. Clicking the name or rating under one still opens the pop-up.
function select(id, details) { titles[id].open && !details ? location.href = titles[id].open : openInfo(id); }

// A finger is wider than a line, so a tap picks any line nearby. If there are several, it asks which one.
let paths;
function linesNear(x, y, reach = 20) {
  paths ??= [...map.querySelectorAll(".hit")].map(p => {
    const points = [], end = p.getTotalLength();
    for (let d = 0; d < end; d += 14) { const q = p.getPointAtLength(d); points.push(q.x, q.y); }
    return { line: lines.find(l => l.id === p.parentElement.dataset.l), points };
  });
  const r = view.getBoundingClientRect(), cx = (view.scrollLeft + x - r.left) / zoom, cy = (view.scrollTop + y - r.top) / zoom;
  return paths.map(({ line, points }) => {
    let best = Infinity;
    for (let i = 0; i < points.length; i += 2) best = Math.min(best, Math.hypot(points[i] - cx, points[i + 1] - cy));
    return { line, far: best * zoom };
  }).filter(p => p.far <= reach).sort((a, b) => a.far - b.far).map(p => p.line);
}
function lineButton(l, onclick) {
  const b = el("button", { type: "button", onclick }, el("i", { className: l.double ? "dbl" : "" }), l.name);
  b.style.setProperty("--c", l.color); b.dataset.line = l.id;
  return b;
}
function choose(near, x, y) {
  const box = $("choose");
  box.replaceChildren(...near.slice(0, 8).map(l => lineButton(l, () => { box.hidden = true; map.dataset.pin = l.id; })));
  box.hidden = false;
  box.style.left = Math.max(8, Math.min(x - box.offsetWidth / 2, innerWidth - box.offsetWidth - 8)) + "px";
  box.style.top = (y - box.offsetHeight - 16 > 8 ? y - box.offsetHeight - 16 : Math.min(y + 20, innerHeight - box.offsetHeight - 8)) + "px";
}

// The Storyline (or Series) button opens a list of every line. Long lists get a search box, and Disney's are grouped and in A to Z order.
{
  const sets = [...new Set(lines.map(l => l.set))], rows = [];
  const find = el("input", { type: "search", placeholder: `Find a ${page.pick.toLowerCase()}`, autocomplete: "off" });
  find.setAttribute("aria-label", find.placeholder);
  const none = el("p", { textContent: "Nothing matches.", hidden: true });
  const groups = sets.map(set => {
    const own = lines.filter(l => l.set === set);
    if (set) own.sort((a, b) => a.name.replace(/^The /, "").localeCompare(b.name.replace(/^The /, "")));
    const grid = el("div", {}, ...own.map(l => {
      const b = lineButton(l, () => { openMenu(null); if (map.dataset.pin !== l.id) map.dataset.pin = l.id; reveal(l); });
      b.append(el("small", { textContent: l.titles.length })); rows.push([b, l.name.toLowerCase()]);
      return b;
    }));
    return el("section", {}, ...(set ? [el("h3", { textContent: set })] : []), grid);
  });
  $("lines").replaceChildren(...(lines.length > 14 ? [find] : []), ...groups, none);
  find.oninput = () => {
    const q = find.value.trim().toLowerCase();
    for (const [b, name] of rows) b.hidden = !name.includes(q);
    for (const g of groups) g.hidden = !g.querySelector("button:not([hidden])");
    none.hidden = groups.some(g => !g.hidden);
  };
  $("p-what").textContent = page.pick + ":";
  $("unpick").onclick = () => { openMenu(null); pin(null); };
}
function setPick() {
  const id = map.dataset.pin, l = lines.find(x => x.id === id), era = id && !l && id !== "main";
  $("p-name").textContent = l?.name ?? (id === "main" ? "Main story" : era ? map.querySelector(`.ph[data-l="${id}"]`).firstChild.textContent.trim() : "All");
  $("pick").style.setProperty("--c", l?.color ?? "#F2DE94");
  $("pick").classList.toggle("lit", !!id); $("unpick").hidden = !id;
}
setPick();
function reveal(line, now) {                                     // scroll to the closest title if none is on screen
  const v = view.getBoundingClientRect(), mid = v.left + v.width / 2;
  const spots = line.titles.map(id => $("c-" + id).getBoundingClientRect());
  const floor = page.plain ? $("story").getBoundingClientRect().top || v.bottom : Infinity;      // these charts scroll up and down too
  if (spots.some(s => s.left >= v.left && s.right <= v.right && (!page.plain || s.top >= v.top && s.bottom <= floor))) return;
  const s = spots.sort((a, b) => Math.abs(a.left - mid) - Math.abs(b.left - mid))[0];
  view.scrollBy({ left: s.left + s.width / 2 - mid, top: s.top + s.height / 2 - v.top - v.height / 2, behavior: now || calm.matches ? "auto" : "smooth" });
}
map.addEventListener("keydown", e => {
  const key = e.target.closest("[data-l]");
  if (key && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); pin(key.dataset.l); }
});
// ---- The Category and Storyline buttons each open a list. Only one is open at a time.
const MENUS = { cat: "charts", pick: "lines" };
function openMenu(which) { for (const b in MENUS) { $(MENUS[b]).hidden = b !== which; $(b).setAttribute("aria-expanded", b === which); } }
for (const b in MENUS) $(b).onclick = () => {
  openMenu($(MENUS[b]).hidden ? b : null);
  if (b === "pick") $("lines").querySelector("[aria-pressed=true]")?.scrollIntoView({ block: "nearest" });
};
addEventListener("pointerdown", e => { if (!e.target.closest("#charts,#cat,#lines,#pick")) openMenu(null); }, true);
addEventListener("pageshow", () => openMenu(null));
addEventListener("keydown", e => { if (e.key !== "Escape" || info.open || seq.open) return;
  for (const b in MENUS) if (!$(MENUS[b]).hidden) { openMenu(null); $(b).focus(); return; }
  if (map.dataset.pin) pin(null); else $("back")?.click();
});
const MAIN = lines.find(l => $("back") && l.keys.includes("main"))?.id ?? "main";       // a show's timeline has a line for its main story
$("main").onclick = () => pin(MAIN);
new MutationObserver(() => {
  $("main").setAttribute("aria-pressed", map.dataset.pin === MAIN);
  for (const b of $("lines").querySelectorAll("button")) b.setAttribute("aria-pressed", b.dataset.line === map.dataset.pin);
  setPick();
}).observe(map, { attributes: true, attributeFilter: ["data-pin"] });

// ---- The summary: whenever a storyline is lit, a panel says what it's about. It starts small and opens for the rest.
let storyOpen = false;
const mainLine = () => ({ id: "main", name: "Main story", color: "#F2DE94", story: page.main, titles: story.filter(id => $("c-" + id).classList.contains("main")) });
function setStory() {
  const id = map.dataset.pin, l = lines.find(x => x.id === id), text = l?.story ?? (id === "main" ? page.main : null);
  $("story").hidden = !text;
  if (!text) { storyOpen = false; return; }
  $("story").style.setProperty("--c", l?.color ?? "#F2DE94");
  $("s-name").textContent = l?.name ?? "Main story";
  const first = text.match(/^.*?[.!?](?= |$)/)[0];
  $("s-tease").textContent = first.replace(/[.]$/, "") + " \u2026";
  $("s-text").textContent = text;
  const stops = l ? story.filter(t => l.titles.includes(t)) : [];
  $("s-stops-h").textContent = stops.length ? page.plain ? `${stops.length} ${page.plain}s, in order` : `${stops.length} stops, in story order` : "";
  $("s-stops").replaceChildren(...stops.map((t, i) => el("li", {}, el("button", { type: "button", onclick: () => openInfo(t) }, el("em", { textContent: i + 1 }), titles[t].t))));
  $("s-all").textContent = `See all ${(l ?? mainLine()).titles.length} in order`;
  $("s-head").setAttribute("aria-expanded", storyOpen);
  $("s-more").firstChild.textContent = storyOpen ? "Minimize" : page.plain ? "Read more" : "Read the story";
  $("s-body").hidden = !storyOpen;
}
$("s-head").onclick = () => { storyOpen = !storyOpen; setStory(); if (storyOpen) $("s-body").scrollTop = 0; };
new MutationObserver(setStory).observe(map, { attributes: true, attributeFilter: ["data-pin"] });

// ---- Zoom: pinch, the slider, the buttons, or Ctrl + scroll. Phones start fitted to the height and scroll sideways.
const W = 6912, H = 2304, stage = document.querySelector(".stage"), slider = $("slider");
let zoom = 1, fitted = true, move = null;
const minZoom = () => Math.min(view.clientWidth / W, view.clientHeight / H), MAX = 2;
const clamp = z => Math.min(MAX, Math.max(minZoom(), z));
const fitZoom = () => view.clientWidth < 800 ? view.clientHeight / page.fit :       // the shows' key and extra episodes are a scroll away on phones
   page.tall ? Math.max(view.clientWidth / W, (view.clientHeight - 78) / (page.plain ? page.fit : H)) : view.clientWidth / W;
const showZoom = z => { slider.value = 1000 * Math.log(z / minZoom()) / Math.log(MAX / minZoom()); };
// A zoom keeps one point of the chart under one point of the screen (x, y).
function startZoom(x = view.clientWidth / 2, y = view.clientHeight / 2) {
  move = { x, y, zoom, cx: (view.scrollLeft + x) / zoom, cy: (view.scrollTop + y) / zoom };
}
function previewZoom(next, x = move.x, y = move.y) {        // smooth: only stretches the picture
  Object.assign(move, { x, y, zoom: clamp(next) });
  const s = move.zoom / zoom;
  stage.style.willChange = "transform";                     // the phone stretches one picture instead of redrawing the chart
  stage.style.transform = `translate(${x + view.scrollLeft - move.cx * move.zoom}px,${y + view.scrollTop - move.cy * move.zoom}px) scale(${s})`;
  showZoom(move.zoom);
}
function endZoom() {                                        // then redraws it sharp at the new size
  if (!move) return;
  const { x, y, cx, cy } = move;
  zoom = move.zoom; move = null; fitted = false;
  stage.style.transform = stage.style.willChange = "";
  view.style.setProperty("--z", zoom);
  view.scrollTo(cx * zoom - x, cy * zoom - y);
  showZoom(zoom); idle();
}
let idleTimer;
function idle() { clearTimeout(idleTimer); idleTimer = setTimeout(sharpen, 250); }
view.addEventListener("scroll", idle, { passive: true });
const zoomBy = (factor, x, y) => { startZoom(x, y); previewZoom(zoom * factor); endZoom(); };
function fit() { zoomBy(fitZoom() / zoom); fitted = true; }

document.querySelector(".zoom").addEventListener("click", e => {
  const how = e.target.dataset.z;
  if (how === "fit") fit();
  else if (how) zoomBy(how === "in" ? 1.15 : 1 / 1.15);
});
slider.addEventListener("input", () => { if (!move) startZoom(); previewZoom(minZoom() * (MAX / minZoom()) ** (slider.value / 1000)); });
slider.addEventListener("change", endZoom);

let pinch = null;
const spread = ([a, b]) => Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY);
const middle = ([a, b]) => [(a.clientX + b.clientX) / 2 - view.offsetLeft, (a.clientY + b.clientY) / 2 - view.offsetTop];
view.addEventListener("touchstart", e => {
  if (e.touches.length !== 2) return;
  e.preventDefault();
  startZoom(...middle(e.touches));
  pinch = { spread: spread(e.touches), zoom };
}, { passive: false });
view.addEventListener("touchmove", e => {
  if (!pinch || e.touches.length < 2) return;
  const next = [pinch.zoom * spread(e.touches) / pinch.spread, ...middle(e.touches)];
  if (!pinch.next) requestAnimationFrame(() => { if (pinch?.next) { previewZoom(...pinch.next); pinch.next = null; } });   // once per frame
  pinch.next = next;
}, { passive: true });                                      // passive, so scrolling never waits for this code
for (const type of ["touchend", "touchcancel"]) view.addEventListener(type, e => { if (pinch && e.touches.length < 2) { if (pinch.next) previewZoom(...pinch.next); pinch = null; endZoom(); } });
for (const type of ["gesturestart", "gesturechange"]) view.addEventListener(type, e => e.preventDefault());   // Safari's own page zoom

let wheelTimer;
view.addEventListener("wheel", e => {                       // trackpad pinch arrives as Ctrl + scroll
  if (!e.ctrlKey) return;
  e.preventDefault();
  const x = e.clientX - view.offsetLeft, y = e.clientY - view.offsetTop;
  if (!move) startZoom(x, y);
  previewZoom(move.zoom * Math.exp(-Math.max(-60, Math.min(60, e.deltaY)) * .006));
  clearTimeout(wheelTimer); wheelTimer = setTimeout(endZoom, 160);
}, { passive: false });

addEventListener("resize", () => { if (fitted) fit(); else showZoom(zoom); });
// On phones, Options shows or hides the other buttons. The chart always ends where the buttons begin.
const tools = document.querySelector(".tools");
let optionsOpen = remember("options") !== "closed";
function setOptions() {
  tools.classList.toggle("open", optionsOpen);
  $("more").setAttribute("aria-expanded", optionsOpen);
}
$("more").onclick = () => { optionsOpen = !optionsOpen; remember("options", optionsOpen ? "open" : "closed"); setOptions(); };
setOptions();
document.documentElement.style.setProperty("--bar", tools.offsetHeight + "px");
fit();
view.scrollTo(0, 0);
// Moving between charts: come back to the same spot, or start at the title named in the address (#reb).
const PLACE = "place:" + location.pathname.split("/").pop();
const spotOf = id => { const c = $("c-" + id); return [c.offsetLeft + c.offsetWidth / 2, c.offsetTop + c.offsetHeight / 2]; };
function goTo(cx, cy, z) { zoomBy(clamp(z) / zoom); view.scrollTo(cx * zoom - view.clientWidth / 2, cy * zoom - view.clientHeight / 2); }
// A lit storyline stays lit on the next chart if it's there too. If nothing was lit, nothing is.
function carry() {
  let keys = [];
  try { keys = JSON.parse(sessionStorage.getItem("storyline")) ?? []; } catch {}
  const line = keys.map(k => lines.find(l => l.keys.includes(k))).find(Boolean), to = keys.includes("main") && !page.plain ? MAIN : line?.id;
  to ? map.dataset.pin = to : delete map.dataset.pin;
  return lines.find(l => l.id === to);
}
{
  const key = location.hash.slice(1), arrived = performance.getEntriesByType("navigation")[0]?.type === "navigate"; let saved = null;
  try { saved = JSON.parse(sessionStorage.getItem(PLACE)); } catch {}
  const line = carry();
  if (titles[key]) { goTo(...spotOf(key), .5); if (lines.some(l => l.titles.includes(key))) $("c-" + key).focus({ preventScroll: true }); }
  else if (saved && !saved.fitted && !(arrived && $("back"))) goTo(saved.cx, saved.cy, saved.zoom);
  else if (line) reveal(line, true);
  if (key) history.replaceState(null, "", location.pathname + location.search);
}
addEventListener("pageshow", e => { if (e.persisted) carry(); });
addEventListener("pagehide", () => {
  const pinned = map.dataset.pin, keys = pinned === "main" ? ["main"] : lines.find(l => l.id === pinned)?.keys ?? [];
  try {
    sessionStorage.setItem("storyline", JSON.stringify(keys));
    sessionStorage.setItem(PLACE, JSON.stringify({ fitted, zoom, cx: (view.scrollLeft + view.clientWidth / 2) / zoom, cy: (view.scrollTop + view.clientHeight / 2) / zoom }));
  } catch {}
});
let room = view.clientHeight;
new ResizeObserver(() => {
  document.documentElement.style.setProperty("--bar", tools.offsetHeight + "px");
  if (view.clientHeight === room) return;                   // the chart kept its size, so don't interrupt a scroll
  room = view.clientHeight;
  if (fitted) fit(); else showZoom(zoom);
}).observe(tools, { box: "border-box" });

// ---- One storyline from start to finish: every poster on it, back to back, on a screen of its own.
let seqLine = null;
function fillSeq() {
  const l = seqLine, ids = inOrder(l);
  seq.style.setProperty("--c", l.color);
  $("q-title").textContent = l.name;
  $("q-count").textContent = `${ids.length} ${page.plain ? page.plain + "s" : "stops"}, ${page.plain === "film" || page.short === "Nintendo" || page.order === "story" && !page.main && !page.plain ? "in order" : page.plain ? "in story order" : order === "story" ? "in story order" : "in release order"}`;
  $("q-about").textContent = l.story;
  for (const b of seq.querySelectorAll("[data-order]")) b.setAttribute("aria-pressed", b.dataset.order === order);
  $("q-list").replaceChildren(...ids.map((id, i) => {
    const t = titles[id], scores = el("span", { className: "scores" });
    if (t.rate) scores.append(chip("im", "\u2605 " + t.rate, t.band, "IMDb user rating"));
    if (t.mc) scores.append(chip("cr", "Metacritic " + String(t.critics).replace(/Season (\d+): /g, "S$1 ").replace(/[^,]+: (?=\d)/g, "").replace(/, */g, " \u00b7 "), t.mc, "Metacritic critic score"));
    const b = el("button", { type: "button", onclick: () => openInfo(id) }, el("span", { className: "pic" }, ...picture(id, "w500"), el("em", { textContent: i + 1 })),
      el("strong", { textContent: t.t }), el("small", { textContent: t.date }), ...(scores.childElementCount ? [scores] : []));
    b.dataset.t = id;
    return el("li", {}, b);
  }));
}
function openSeq(l) { if (seq.open) return; seqLine = l; fillSeq(); seq.showModal(); seq.scrollTop = 0; seq.focus(); }
$("s-all").onclick = () => openSeq(lines.find(l => l.id === map.dataset.pin) ?? mainLine());
$("q-back").onclick = () => seq.close();
seq.addEventListener("close", () => { if (!$("story").hidden) $("s-all").focus({ preventScroll: true }); });
seq.querySelector(".order").addEventListener("click", e => { if (e.target.dataset.order) { order = e.target.dataset.order; fillSeq(); } });

// ---- Pop-up: the poster grows out of the chart, then the details fade in.
const big = info.querySelector(".big");
let current, openLine = null, closing = false;

function fill(id) {
  const t = titles[id], count = page.order === "story" ? story : release;
  current = id;
  big.className = "big" + (t.kind === "Series" ? " tv" : "") + (t.still ? " still" : "");
  info.classList.toggle("wide", !!t.still);
  info.classList.toggle("bare", !!t.still && !t.poster);
  big.replaceChildren(...picture(id, "w780"));
  $("i-num").textContent = t.place ?? `${page.count} ${count.indexOf(id) + 1} of ${count.length}`;
  $("i-title").textContent = t.t;
  const meta = [];
  if (!t.rate || page.plain) meta.push(chip("", t.show ?? t.kind, [t.color ?? "#465566", "#fff"]));
  if (t.rate) meta.push(chip("rate", "IMDb \u2605 " + t.rate, t.band, "IMDb user rating"));
  if ("critics" in t) {
    const critics = el("span", { className: "critics", title: "Metacritic critic score out of 100" }, "Metacritic ", el("strong", { textContent: t.critics ?? "no score" }));
    if (t.mc) [critics.style.background, critics.style.color] = t.mc;
    meta.push(critics);
  }
  $("i-meta").replaceChildren(...meta, ...[t.rate && !page.plain && t.kind, t.date, t.group].filter(Boolean).map(s => el("span", { textContent: s })));
  $("i-about").textContent = t.about;
  $("i-link").hidden = !t.link;
  if (t.link) { $("i-link").href = t.link.href; $("i-link").textContent = t.link.text + " \u2192"; }
  $("i-eps").hidden = !t.eps;
  if (t.eps) $("i-eps").replaceChildren(el("h3", { textContent: t.eps.length > 1 ? `${t.eps.length} episodes` : "1 episode" }),
    el("ul", {}, ...t.eps.map(([s, e, name]) => el("li", {}, el("span", { textContent: `S${s} E${e}` }), name))));
  const here = lines.filter(l => l.titles.includes(id));
  $("i-lines-h").textContent = here.length ? page.plain ? "Series" : "Storylines in this one" : t.eps ? "Not part of a longer storyline" : "This one stands on its own";
  $("i-lines").replaceChildren(...here.map(l => {
    const swatch = el("i", { className: l.double ? "dbl" : "" }), ids = inOrder(l);
    const b = el("button", { type: "button", onclick: () => { openLine = openLine === l ? null : l; showLine(true); } },
      swatch, l.name, el("small", { textContent: `${ids.indexOf(id) + 1} of ${ids.length}` }));
    b.style.setProperty("--c", l.color); b.dataset.line = l.id;
    return b;
  }));
  if (openLine && !here.includes(openLine)) openLine = null;
}
function showLine(scroll) {
  const row = $("i-row"), l = openLine;
  row.hidden = !l;
  for (const b of $("i-lines").children) {
    b.setAttribute("aria-pressed", b.dataset.line === l?.id);
    const ids = inOrder(lines.find(x => x.id === b.dataset.line));
    b.lastChild.textContent = `${ids.indexOf(current) + 1} of ${ids.length}`;
  }
  if (!l) return;
  row.style.setProperty("--c", l.color);
  $("i-row-h").textContent = l.name; $("i-row-about").textContent = l.story;
  for (const b of row.querySelectorAll("[data-order]")) b.setAttribute("aria-pressed", b.dataset.order === order);
  $("i-list").replaceChildren(...inOrder(l).map((id, i) => {
    const pic = el("span", { className: "pic" }, ...picture(id, "w342"), el("em", { textContent: i + 1 }));
    const b = el("button", { type: "button", onclick: () => { if (id !== current) { swap(id); } } },
      pic, titles[id].t, el("small", { textContent: [titles[id].show, titles[id].date].filter(Boolean).join(" ") }));
    if (id === current) b.setAttribute("aria-current", "true");
    return el("li", { className: titles[id].still ? "still" : "" }, b);
  }));
  const me = $("i-list").querySelector("[aria-current]").parentElement, list = $("i-list");
  list.scrollLeft = me.offsetLeft - list.offsetLeft - (list.clientWidth - me.offsetWidth) / 2;
  if (scroll) row.scrollIntoView({ block: "nearest", behavior: calm.matches ? "auto" : "smooth" });
}
function swap(id) {
  fill(id); showLine(false);
  if (!calm.matches) big.animate([{ opacity: .2, transform: "scale(.97)" }, { opacity: 1, transform: "none" }], { duration: 260, easing: "ease-out" });
  $("i-list").querySelector("[aria-current]").focus({ preventScroll: true });
  info.scrollTo({ top: 0, behavior: calm.matches ? "auto" : "smooth" });
}
function grow(reverse) {
  if (calm.matches) return Promise.resolve();
  const frame = source().querySelector(".frame,.pic"), from = frame.getBoundingClientRect(), to = big.getBoundingClientRect();
  if (!to.width || from.right < 0 || from.left > innerWidth || from.bottom < 0 || from.top > innerHeight) return big.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 200, direction: reverse ? "reverse" : "normal" }).finished;
  return big.animate([
    { transform: `translate(${from.left - to.left}px,${from.top - to.top}px) scale(${from.width / to.width},${from.height / to.height})` },
    { transform: "none" },
  ], { duration: reverse ? 280 : 420, easing: "cubic-bezier(.2,.8,.2,1)", direction: reverse ? "reverse" : "normal", fill: "both" }).finished;
}
// The pop-up grows out of the poster that was clicked: on the chart, or in the full list.
const source = () => (seq.open && $("q-list").querySelector(`[data-t="${current}"]`)) || $("c-" + current);
async function openInfo(id) {
  if (info.open) return;
  openLine = null; fill(id); showLine(false);
  info.showModal(); info.scrollTop = 0;
  const card = source(); card.style.visibility = "hidden";
  requestAnimationFrame(() => info.classList.add("on"));
  const move = grow(false);
  await move; card.style.visibility = "";
  big.getAnimations().forEach(a => a.cancel());
}
async function closeInfo(after) {
  if (!info.open || closing) return;
  closing = true; info.scrollTop = 0; info.classList.remove("on");
  await grow(true);
  big.getAnimations().forEach(a => a.cancel());
  info.close(); closing = false;
  if (seq.open) fillSeq();                                  // the order may have changed in the pop-up
  source().focus({ preventScroll: true });
  after?.();
}
info.addEventListener("cancel", e => { e.preventDefault(); closeInfo(); });
info.addEventListener("click", e => { if (e.target === info) closeInfo(); });
$("i-close").onclick = () => closeInfo();
$("i-show").onclick = () => { const id = openLine.id; closeInfo(() => { seq.close(); map.dataset.pin = id; }); };
info.querySelector(".order").addEventListener("click", e => { if (e.target.dataset.order) { order = e.target.dataset.order; showLine(false); } });
