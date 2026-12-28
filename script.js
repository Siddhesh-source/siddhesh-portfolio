const $ = (id) => document.getElementById(id);
const root = document.documentElement;
const smooth = matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";

$("theme").onclick = () => {
  root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
  try { localStorage.theme = root.dataset.theme; } catch {}
};

// Featured projects: page scroll decides which card is on top and how far the others sit back.
const cards = [...$("deck").children];
let starts = [], pin = 0, current = 0, queued = false;

const measure = () => {
  const gap = parseFloat(getComputedStyle($("deck")).rowGap);
  pin = parseFloat(getComputedStyle(cards[0]).scrollMarginTop);
  let y = $("deck").getBoundingClientRect().top + scrollY - pin;
  starts = cards.map((c) => { const at = y; y += c.offsetHeight + gap; return at; });
  update();
};
const update = () => {
  queued = false;
  let top = 0; // 2.4 means card 3 is on top and card 4 has covered 40% of it
  for (let i = 1; i < cards.length; i++) top += Math.max(0, Math.min(1, 1 - (starts[i] - scrollY) / cards[i - 1].offsetHeight));
  cards.forEach((c, i) => {
    const depth = Math.max(0, Math.min(3, top - i));
    c.style.setProperty("--d", depth.toFixed(3));
    c.style.setProperty("--o", Math.min(1, 3 - depth).toFixed(3));
  });
  current = Math.round(top);
};
const go = (i) => scrollTo({ top: starts[i] + 1, behavior: smooth });

cards.forEach((c, i) => c.addEventListener("focusin", () => { if (i !== current) go(i); }));
addEventListener("scroll", () => { if (!queued) { queued = true; requestAnimationFrame(update); } }, { passive: true });
new ResizeObserver(measure).observe(document.body);
measure();

// Filter the grid. Cards glide to their new places where the browser supports it.
const cells = [...$("cells").children], buttons = [...$("filters").children];
const FIRST = 6;
let tag = "all", expanded = false;
const filter = () => {
  buttons.forEach((b) => b.setAttribute("aria-pressed", b.dataset.filter === tag));
  const match = cells.filter((c) => tag === "all" || c.dataset.tags.split(" ").includes(tag));
  cells.forEach((c) => (c.hidden = !match.includes(c) || (!expanded && match.indexOf(c) >= FIRST)));
  $("more").hidden = expanded || match.length <= FIRST;
  $("more").textContent = `Show ${match.length - FIRST} more`;
  $("shown").textContent = `${cells.filter((c) => !c.hidden).length} projects shown`;
};
buttons.forEach((b) => (b.onclick = () => {
  tag = b.dataset.filter;
  smooth === "smooth" && document.startViewTransition ? document.startViewTransition(filter) : filter();
}));
$("more").onclick = () => {
  expanded = true;
  filter();
  cells.filter((c) => !c.hidden)[FIRST].firstElementChild.focus({ preventScroll: true });
};
filter();

// Project details. Each one has its own address, so it can be shared and the back button closes it.
const panel = $("panel"), PRE = "#project-";
const every = [...document.querySelectorAll("template[id^=d-]")].map((t) => t.id.slice(2));
let list = [], shown = "";
const show = (id) => {
  shown = id;
  $("panel-body").replaceChildren($("d-" + id).content.cloneNode(true));
  const i = list.indexOf(id);
  $("place").textContent = `${i + 1} of ${list.length}`;
  $("prev").disabled = i === 0;
  $("next").disabled = i === list.length - 1;
  if (!panel.open) panel.showModal();
  panel.scrollTop = 0;
  $("panel-title").focus({ preventScroll: true });
};
const open = (id, inGrid) => {
  list = inGrid ? cells.filter((c) => !c.hidden).map((c) => c.firstElementChild.dataset.open) : every;
  show(id);
};
const step = (by) => {
  const id = list[list.indexOf(shown) + by];
  if (!id) return;
  history.replaceState(history.state, "", PRE + id);
  show(id);
};
document.querySelectorAll("[data-open]").forEach((el) => (el.onclick = (e) => {
  if (e.ctrlKey || e.metaKey || e.shiftKey) return; // let people open the repository in a new tab
  e.preventDefault();
  history.pushState({ panel: true }, "", PRE + el.dataset.open);
  open(el.dataset.open, el.matches(".cell"));
}));
$("prev").onclick = () => step(-1);
$("next").onclick = () => step(1);
$("close").onclick = () => panel.close();
panel.onclick = (e) => { if (e.target === panel) panel.close(); };
panel.onkeydown = (e) => { if (e.target.matches("video")) return; if (e.key === "ArrowLeft") step(-1); if (e.key === "ArrowRight") step(1); };
panel.onclose = () => {
  if (history.state?.panel) history.back();
  else if (location.hash.startsWith(PRE)) history.replaceState(null, "", location.pathname + location.search);
};
const fromAddress = () => {
  const id = location.hash.startsWith(PRE) && location.hash.slice(PRE.length);
  if (id && $("d-" + id)) open(id);
  else if (panel.open) panel.close();
};
addEventListener("popstate", fromAddress);
fromAddress();

// Resume viewer. The PDF loads only when somebody opens it.
const resume = $("resume");
document.querySelectorAll("[data-resume]").forEach((b) => (b.onclick = () => {
  const frame = resume.querySelector("iframe");
  if (frame && !frame.src) frame.src = frame.dataset.src;
  resume.showModal();
}));
resume.querySelector("[data-close]").onclick = () => resume.close();
resume.onclick = (e) => { if (e.target === resume) resume.close(); };

// Highlight the section being read.
const links = [...document.querySelectorAll(".nav nav a[href^='#']")];
const seen = new IntersectionObserver((es) => es.forEach((e) => {
  const a = links.find((l) => l.hash === "#" + e.target.id);
  e.isIntersecting ? a.setAttribute("aria-current", "true") : a.removeAttribute("aria-current");
}), { rootMargin: "-45% 0px -50% 0px" });
links.forEach((l) => seen.observe(document.querySelector(l.hash)));
// Contact is short, so on tall screens it only counts as read at the very end of the page.
let ended = false;
addEventListener("scroll", () => {
  const end = innerHeight + scrollY >= root.scrollHeight - 4;
  if (end === ended) return;
  ended = end;
  const contact = links.find((l) => l.hash === "#contact");
  end ? contact.setAttribute("aria-current", "true") : contact.removeAttribute("aria-current");
}, { passive: true });

$("copy").onclick = async () => {
  try { await navigator.clipboard.writeText("csiddhesh3011@gmail.com"); $("copy").textContent = "Copied"; $("said").textContent = "Email address copied"; }
  catch { $("copy").textContent = "Press Ctrl+C"; getSelection().selectAllChildren(document.querySelector(".mail a")); }
  setTimeout(() => ($("copy").textContent = "Copy"), 2000);
};
