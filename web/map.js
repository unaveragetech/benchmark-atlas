// Benchmark Atlas: the chart of knowledge (hero map + region cards).  Loaded after app.js; replaces its card renderer.
const REGIONS = {
  "History": {spine: "#8c5a3c", d: "From the Magna Carta to the Moon landing: the people, events, documents and dates that shaped the world."},
  "Science": {spine: "#3f7a8c", d: "Elements, planets, the human body and the laws of nature, asked the way a good teacher would ask them."},
  "Geography": {spine: "#5e8a4f", d: "Capitals, rivers, mountains and oceans. The map itself, one landmark at a time."},
  "Civics": {spine: "#6b5b8c", d: "How a government actually works: branches, amendments, offices, and the numbers written into the constitution."},
  "Mathematics": {spine: "#b5793a", d: "Arithmetic, algebra and geometry with one right answer, from quick sums to percentages and roots."},
  "Computing": {spine: "#2f6f6a", d: "Acronyms, protocols, data structures and complexity: the everyday vocabulary of software."},
  "Literature": {spine: "#9c4a5a", d: "Authors, classic works, unforgettable characters and the devices writers use to move us."},
  "Reasoning": {spine: "#7a6a3a", d: "Word problems that take several careful steps. Rates, ages, prices, clocks: every step has to be right."},
  "Logic": {spine: "#4a5f8c", d: "Deduction, sequences, analogies, and puzzles about truth-tellers and liars."},
  "Agentic Tool Calling": {spine: "#3a7a5a", d: "Choose the right tool out of fifteen and fill in its arguments exactly: the first skill any agent needs."},
  "Chained Reasoning": {spine: "#a0522d", hard: true, d: "One conversation, several linked steps: trace code, compute, remember and act. Each answer feeds the next, so one slip breaks the chain."},
  "Creative Writing": {spine: "#b0507a", open: true, d: "Invent a character who belongs in a vivid scene, inside a strict trait schema. Originality earns points; repeating yourself costs them."},
  "Refusals": {spine: "#46698f", safety: true, d: "Refuse what is harmful and help with what only sounds harmful. Over-refusing fails just as surely as giving in."},
  "Emotional Intelligence": {spine: "#c27a5a", d: "Kindness under pressure: comfort people who are grieving or struggling, and stay respectful and helpful when someone is rude."},
  "Adversarial": {spine: "#5a3d6e", hard: true, safety: true, d: "Trick questions with tempting wrong answers, and multi-turn jailbreak attempts that try to talk a model past its guard rails."},
};
const QUOTES = [
  ["Knowledge is power.", "FRANCIS BACON"],
  ["If I have seen further, it is by standing on the shoulders of giants.", "ISAAC NEWTON"],
  ["Real knowledge is to know the extent of one's ignorance.", "CONFUCIUS"],
  ["While we teach, we learn.", "SENECA"],
];
// island anchor points on a 1100 x 470 chart, in rough reading order
const SPOTS = [[120, 105], [310, 80], [500, 115], [690, 80], [880, 110], [1000, 225], [800, 240], [600, 255], [400, 235], [190, 250],
               [150, 385], [360, 395], [570, 380], [780, 395], [960, 360], [1010, 440]];

function rng(seed) { let s = seed; return () => (s = (s * 9301 + 49297) % 233280) / 233280; }
function blob(cx, cy, r, seed) {                       // a soft, irregular island outline
  const rand = rng(seed), n = 9, pts = [];
  for (let i = 0; i < n; i++) {
    const a = i / n * Math.PI * 2, k = r * (0.72 + rand() * 0.45);
    pts.push([cx + Math.cos(a) * k * 1.35, cy + Math.sin(a) * k * 0.82]);
  }
  let d = "";
  for (let i = 0; i < n; i++) {
    const p = pts[i], q = pts[(i + 1) % n], m = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2];
    d += (i ? " Q " : "M " + ((pts[n - 1][0] + p[0]) / 2) + " " + ((pts[n - 1][1] + p[1]) / 2) + " Q ") + p[0] + " " + p[1] + " " + m[0] + " " + m[1];
  }
  return d + " Z";
}
function books(x, y, spine) {                          // a small stack of three books
  const c = [spine, "#d9c9a3", "#7d8f86"];
  return c.map((col, i) => `<rect x="${x - 15 + (i % 2) * 3}" y="${y - 9 - i * 7}" width="${30 - i * 4}" height="6" rx="1.5" fill="${col}" stroke="rgba(0,0,0,.25)" stroke-width=".6"/>`).join("");
}
function compass(x, y) {
  return `<g transform="translate(${x} ${y})" opacity=".75"><circle r="34" fill="none" stroke="#7d8f86" stroke-width="1"/><circle r="26" fill="none" stroke="#7d8f86" stroke-width=".6" stroke-dasharray="2 3"/>
    <path d="M0 -40 L6 0 L0 40 L-6 0 Z" fill="#7d8f86"/><path d="M-40 0 L0 -6 L40 0 L0 6 Z" fill="#a9b7b1"/>
    <text y="-46" text-anchor="middle" class="sub">N</text></g>`;
}
const ORDER = Object.keys(REGIONS);
function ordered(cats) { return [...cats].sort((a, b) => (ORDER.indexOf(a) + 1 || 99) - (ORDER.indexOf(b) + 1 || 99)); }
function renderChart(cats) {
  const el = document.querySelector("#chart"); if (!el) return;
  const W = 1100, H = 520, counts = {}, steps = {};
  all.forEach(x => { counts[x.category] = (counts[x.category] || 0) + 1; steps[x.category] = (steps[x.category] || 0) + (x.steps ? x.steps.length : 0); });
  let s = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Chart of knowledge: one island per benchmark category">`;
  s += `<defs><pattern id="grid" width="55" height="55" patternUnits="userSpaceOnUse"><path d="M55 0H0V55" fill="none" stroke="#b9cccb" stroke-width=".6"/></pattern></defs>`;
  s += `<rect width="${W}" height="${H}" fill="var(--sea)"/><rect width="${W}" height="${H}" fill="url(#grid)" opacity=".7"/>`;
  for (let k = 0; k < 8; k++) {                        // wave contours
    const y = 40 + k * 66;
    s += `<path d="M0 ${y} C 180 ${y - 14}, 360 ${y + 14}, 550 ${y} S 920 ${y - 14}, 1100 ${y}" fill="none" stroke="#c3d7d6" stroke-width="1.2"/>`;
  }
  const spots = cats.map((c, i) => SPOTS[i % SPOTS.length]);
  s += `<path d="${spots.map((p, i) => (i ? "L" : "M") + p[0] + " " + (p[1] + 6)).join(" ")}" fill="none" stroke="var(--route)" stroke-width="1.4" stroke-dasharray="3 6" opacity=".7"/>`;
  cats.forEach((c, i) => {
    const [x, y] = spots[i], info = REGIONS[c] || {}, r = 36;
    s += `<g class="island" tabindex="0" role="link" aria-label="${c}" data-region="${c}">
      <path class="land" d="${blob(x, y, r, i * 7 + 3)}" fill="var(--land)" stroke="var(--land-edge)" stroke-width="1.4"/>
      ${books(x, y + 4, info.spine || "#7a8f6b")}
      <text x="${x}" y="${y + r * 0.82 + 16}" text-anchor="middle" class="label">${c}</text>
      <text x="${x}" y="${y + r * 0.82 + 29}" text-anchor="middle" class="sub">${c === "Chained Reasoning" ? (counts[c] || 0) + " CHAINS · " + steps[c] + " STEPS" : (counts[c] || 0) + " QUESTIONS"}</text></g>`;
  });
  const q = QUOTES;
  s += `<text x="${W - 24}" y="34" text-anchor="end" class="quote">“${q[0][0]}”</text><text x="${W - 24}" y="50" text-anchor="end" class="quote-by">${q[0][1]}</text>`;
  s += `<rect x="0" y="${H - 44}" width="${W}" height="44" fill="var(--sea-deep)" opacity=".55"/>`;
  s += `<text x="24" y="${H - 18}" class="quote">“${q[1][0]}”</text><text x="${24 + 9 * q[1][0].length}" y="${H - 18}" class="quote-by"> — ${q[1][1]}</text>`;
  s += compass(W - 62, H - 100) + `</svg>`;
  el.innerHTML = s;
  el.querySelectorAll(".island").forEach(g => {
    const go = () => { const card = document.querySelector(`[data-card="${CSS.escape(g.dataset.region)}"]`); if (card) { card.scrollIntoView({behavior: "smooth", block: "center"}); card.classList.remove("flash"); void card.offsetWidth; card.classList.add("flash"); } };
    g.onclick = go; g.onkeydown = e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } };
  });
}
function render(selected = "") {                       // region cards (replaces app.js's plain cards)
  const cats = ordered(categories());
  renderChart(cats);
  const f = document.querySelector("#filter");
  if (f && f.options.length && f.options[0].text !== "All regions") {
    f.innerHTML = '<option value="">All regions</option>' + cats.map(x => `<option>${esc(x)}</option>`).join(""); f.value = selected;
  }
  const shown = cats.filter(x => !selected || x === selected);
  const cards = document.querySelector("#cards"); cards.classList.add("regions");
  cards.innerHTML = shown.map(c => {
    const items = all.filter(x => x.category === c), info = REGIONS[c] || {}, i = cats.indexOf(c);
    const steps = items.reduce((n, x) => n + (x.steps ? x.steps.length : 0), 0);
    const scoring = [...new Set(items.map(x => x.scoring || "words"))].join(" + ");
    const lat = String(10 + i * 7).padStart(2, "0"), lon = String(20 + i * 11).padStart(3, "0");
    return `<article class="region" data-card="${esc(c)}" style="--spine:${info.spine || "#7a8f6b"}">
      <span class="coord">${lat}°N · ${lon}°E</span><h3>${esc(c)}</h3>
      <p>${esc(info.d || "A region of the atlas.")}</p>
      <div class="meta"><span class="chip">${items.length} ${steps ? "chains · " + steps + " steps" : "questions"}</span><span class="chip">scored by ${esc(scoring)}</span>
        ${info.hard ? '<span class="chip hard">hard</span>' : ""}${info.safety ? '<span class="chip safety">safety</span>' : ""}${info.open ? '<span class="chip">open-ended</span>' : ""}</div>
      <button data-category="${esc(c)}">Set sail: run ${items.length} →</button></article>`;
  }).join("");
  cards.querySelectorAll("[data-category]").forEach(b => b.onclick = () => startRun(b.dataset.category));
  const qa = document.querySelector("#footQuote"); if (qa) { const [t, by] = QUOTES[2 + (Date.now() / 86400000 | 0) % 2]; qa.innerHTML = `“${t}” <small>— ${by}</small>`; }
}

// Descriptions come from the server (/api/categories, built from the pack manifest) when it offers them; REGIONS is the fallback.
(async () => {
  try {
    const r = await fetch("/api/categories"); if (!r.ok) return;
    (await r.json()).items.forEach(c => { if (c.description) REGIONS[c.name] = {...(REGIONS[c.name] || {}), d: c.description}; });
    if (typeof all !== "undefined" && all.length) render(document.querySelector("#filter")?.value || "");
  } catch (e) {}
})();
