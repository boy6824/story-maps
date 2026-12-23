const $ = id => document.getElementById(id);
const { page, titles, lines, story, release } = JSON.parse($("data").textContent);
const IMAGE = "https://image.tmdb.org/t/p/";
const map = document.querySelector(".map"), view = document.querySelector(".view");
const calm = matchMedia("(prefers-reduced-motion: reduce)");
const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
const remember = (key, value) => { try { if (value === undefined) return localStorage.getItem(key); localStorage.setItem(key, value); } catch { return null; } };

// ---- Posters: the simple artwork sits underneath, so it shows if an image is missing.
let simple = new URLSearchParams(location.search).get("posters") === "simple" || remember("posters") === "simple";
function picture(id, size) {
  const art = $("c-" + id).querySelector(".art").cloneNode(true);
  art.setAttribute("preserveAspectRatio", "xMidYMid slice");
  if (simple || !titles[id].poster) return [art];
  const img = el("img", { alt: "", src: IMAGE + size + titles[id].poster });
  img.onerror = () => img.remove();
  return [art, img];
}
function setStyle() {
  document.body.classList.toggle("simple", simple);
  $("style").textContent = simple ? "Real posters" : "Simple posters";
  if (simple) return;
  for (const card of document.querySelectorAll(".card")) {
    const { poster } = titles[card.dataset.id], frame = card.querySelector(".frame");
    if (!poster || frame.querySelector("img")) continue;
    const img = el("img", { alt: "", src: IMAGE + "w500" + poster });
    img.onerror = () => { img.remove(); console.warn("No poster image for", card.dataset.id); };
    frame.append(img);
  }
}
$("style").onclick = () => { simple = !simple; remember("posters", simple ? "simple" : "real"); setStyle(); };
setStyle();

// ---- Rating colors: one switch for IMDb, one for Metacritic.
for (const id of ["c-imdb", "c-mc"]) {
  let on = remember(id) !== "off";
  const set = () => { document.body.classList.toggle("plain-" + id, !on); $(id).setAttribute("aria-pressed", on); };
  $(id).onclick = () => { on = !on; remember(id, on ? "on" : "off"); set(); };
  set();
}

// ---- Highlighting: click a line, a name in the key, a group or Main story to keep it lit.
const pin = id => id && map.dataset.pin !== id ? map.dataset.pin = id : delete map.dataset.pin;
map.addEventListener("click", e => {
  const card = e.target.closest(".card");
  card ? openInfo(card.dataset.id) : pin(e.target.closest("[data-l]")?.dataset.l);
});
map.addEventListener("keydown", e => {
  const key = e.target.closest("[data-l]");
  if (key && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); pin(key.dataset.l); }
});
addEventListener("keydown", e => { if (e.key === "Escape" && !info.open) pin(null); });
$("main").onclick = () => pin("main");
new MutationObserver(() => $("main").setAttribute("aria-pressed", map.dataset.pin === "main")).observe(map, { attributes: true, attributeFilter: ["data-pin"] });

// ---- Zoom: pinch, the slider, the buttons, or Ctrl + scroll. Phones start fitted to the height and scroll sideways.
const W = 6912, H = 2304, stage = document.querySelector(".stage"), slider = $("slider");
let zoom = 1, fitted = true, move = null;
const minZoom = () => Math.min(view.clientWidth / W, view.clientHeight / H), MAX = 2;
const clamp = z => Math.min(MAX, Math.max(minZoom(), z));
const fitZoom = () => view.clientWidth < 800 ? view.clientHeight / H : view.clientWidth / W;
const showZoom = z => { slider.value = 1000 * Math.log(z / minZoom()) / Math.log(MAX / minZoom()); };
// A zoom keeps one point of the chart under one point of the screen (x, y).
function startZoom(x = view.clientWidth / 2, y = view.clientHeight / 2) {
  move = { x, y, zoom, cx: (view.scrollLeft + x) / zoom, cy: (view.scrollTop + y) / zoom };
}
function previewZoom(next, x = move.x, y = move.y) {        // smooth: only stretches the picture
  Object.assign(move, { x, y, zoom: clamp(next) });
  const s = move.zoom / zoom;
  stage.style.transform = `translate(${x + view.scrollLeft - move.cx * move.zoom}px,${y + view.scrollTop - move.cy * move.zoom}px) scale(${s})`;
  showZoom(move.zoom);
}
function endZoom() {                                        // then redraws it sharp at the new size
  if (!move) return;
  const { x, y, cx, cy } = move;
  zoom = move.zoom; move = null; fitted = false;
  stage.style.transform = "";
  map.style.zoom = zoom;
  view.scrollTo(cx * zoom - x, cy * zoom - y);
  showZoom(zoom);
}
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
  e.preventDefault();
  previewZoom(pinch.zoom * spread(e.touches) / pinch.spread, ...middle(e.touches));
}, { passive: false });
for (const type of ["touchend", "touchcancel"]) view.addEventListener(type, e => { if (pinch && e.touches.length < 2) { pinch = null; endZoom(); } });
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
new ResizeObserver(() => {
  document.documentElement.style.setProperty("--bar", tools.offsetHeight + "px");
  if (fitted) fit(); else showZoom(zoom);
}).observe(tools);

// ---- Pop-up: the poster grows out of the chart, then the details fade in.
const info = $("info"), big = info.querySelector(".big");
let current, openLine = null, order = "story", closing = false;
const inOrder = line => (order === "story" ? story : release).filter(id => line.titles.includes(id));

function fill(id) {
  const t = titles[id], count = page.order === "story" ? story : release;
  current = id;
  big.className = "big" + (t.kind === "Series" ? " tv" : "");
  big.replaceChildren(...picture(id, "w780"));
  $("i-num").textContent = `${page.count} ${count.indexOf(id) + 1} of ${count.length}`;
  $("i-title").textContent = t.t;
  const rate = el("b", { textContent: "IMDb ★ " + t.rate, title: "IMDb user rating" });
  const critics = el("span", { className: "critics", title: "Metacritic critic score out of 100" }, "Metacritic ", el("strong", { textContent: t.critics ?? "no score" }));
  if (t.mc) [critics.style.background, critics.style.color] = t.mc;
  [rate.style.background, rate.style.color] = t.band;
  $("i-meta").replaceChildren(rate, critics, ...[t.kind, t.date, t.group].map(s => el("span", { textContent: s })));
  $("i-about").textContent = t.about;
  const here = lines.filter(l => l.titles.includes(id));
  $("i-lines-h").textContent = here.length ? "Storylines in this one" : "This one stands on its own";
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
  $("i-row-h").textContent = l.name;
  for (const b of row.querySelectorAll("[data-order]")) b.setAttribute("aria-pressed", b.dataset.order === order);
  $("i-list").replaceChildren(...inOrder(l).map((id, i) => {
    const pic = el("span", { className: "pic" }, ...picture(id, "w342"), el("em", { textContent: i + 1 }));
    const b = el("button", { type: "button", onclick: () => { if (id !== current) { swap(id); } } },
      pic, titles[id].t, el("small", { textContent: titles[id].date }));
    if (id === current) b.setAttribute("aria-current", "true");
    return el("li", {}, b);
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
  const frame = $("c-" + current).querySelector(".frame"), from = frame.getBoundingClientRect(), to = big.getBoundingClientRect();
  if (!to.width || from.right < 0 || from.left > innerWidth || from.bottom < 0 || from.top > innerHeight) return big.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 200, direction: reverse ? "reverse" : "normal" }).finished;
  return big.animate([
    { transform: `translate(${from.left - to.left}px,${from.top - to.top}px) scale(${from.width / to.width},${from.height / to.height})` },
    { transform: "none" },
  ], { duration: reverse ? 280 : 420, easing: "cubic-bezier(.2,.8,.2,1)", direction: reverse ? "reverse" : "normal", fill: "both" }).finished;
}
async function openInfo(id) {
  if (info.open) return;
  openLine = null; fill(id); showLine(false);
  info.showModal(); info.scrollTop = 0;
  const card = $("c-" + id); card.style.visibility = "hidden";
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
  $("c-" + current).focus({ preventScroll: true });
  after?.();
}
info.addEventListener("cancel", e => { e.preventDefault(); closeInfo(); });
info.addEventListener("click", e => { if (e.target === info) closeInfo(); });
$("i-close").onclick = () => closeInfo();
$("i-show").onclick = () => { const id = openLine.id; closeInfo(() => { map.dataset.pin = id; }); };
info.querySelector(".order").addEventListener("click", e => { if (e.target.dataset.order) { order = e.target.dataset.order; showLine(false); } });
