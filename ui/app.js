const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const pct = (x, d = 1) => (100 * x).toFixed(d) + "%";
async function api(name, body = {}) {
  const r = await fetch("/api/" + name, { method: "POST", headers: { "Content-Type": "application/json", "X-App": "1" }, body: JSON.stringify(body) });
  const data = await r.json();
  if (!r.ok) throw new Error(data.error || r.statusText);
  return data;
}
async function busy(out, label, fn) {
  out.innerHTML = `<div class="load"><i></i><span>${esc(label)}</span></div>`;
  try { const html = await fn(); if (html !== undefined) out.innerHTML = html; }
  catch (e) { out.innerHTML = `<p class="err">${esc(e.message)}</p>`; }
}
api("status").then((s) => { const el = $("#model"); if (el) { el.textContent = s.model || "no model running"; el.classList.toggle("off", !s.model); } });


let rows = [], slot = "a", sel = { a: 0, b: 2 };
function paint() {
  for (const s of ["a", "b"]) { const r = rows[sel[s]]; $(`#${s}n`).textContent = r.run; $(`#${s}s`).textContent = `${pct(r.score)} correct`; }
  $$(".row").forEach((el, i) => (el.className = "row" + (i === sel.a ? " a" : i === sel.b ? " b" : "")));
}
function setSlot(s) { slot = s; $$("#pick button").forEach((b) => b.classList.toggle("on", b.dataset.s === s)); }
$$("#pick button").forEach((b) => (b.onclick = () => setSlot(b.dataset.s)));
$("#cmp").onclick = () => busy($("#verdict"), "Testing the difference", async () => {
  const r = await api("compare", { a: rows[sel.a].run, b: rows[sel.b].run });
  const n = r.both + r.only_a + r.only_b + r.neither;
  const part = (v, c, t) => `<i title="${t}: ${v}" style="width:${(100 * v) / n}%;background:${c}"></i>`;
  return `<div class="result"><div><small>Gap, A minus B</small><strong>${(r.gap >= 0 ? "+" : "") + pct(r.gap)}</strong></div><div><small>p value</small><strong>${r.p.toFixed(3)}</strong></div><div><div class="words">${r.p < 0.05 ? "This gap is unlikely to be luck." : "This gap could easily be luck."}</div>
    <div class="split">${part(r.both, "#111", "both right")}${part(r.only_a, "#6d28d9", "only A right")}${part(r.only_b, "#0891b2", "only B right")}${part(r.neither, "#ddd", "both wrong")}</div>
    <small>${r.both} both right · ${r.only_a} only A · ${r.only_b} only B · ${r.neither} both wrong</small></div></div>`;
});
$("#grade").onclick = () => busy($("#g"), "Grading", async () => {
  const r = await api("grade", { gold: $("#gold").value, answer: $("#ans").value });
  return r.gradable ? `<div class="stamp ${r.passed ? "pass" : "fail"}">${r.passed ? "PASS" : "FAIL"}</div>` : `<p class="err">The reference needs to contain one number.</p>`;
});
busy($("#board"), "Computing confidence intervals", async () => {
  rows = (await api("runs")).rows;
  const lo = Math.floor(Math.min(...rows.map((r) => r.low)) * 10) / 10, hi = Math.ceil(Math.max(...rows.map((r) => r.high)) * 10) / 10;
  const x = (v) => (100 * (v - lo)) / (hi - lo);
  $("#board").innerHTML = rows.map((r) => `<button class="row"><span>${esc(r.run)}</span><span class="ci"><i style="left:${x(r.low)}%;width:${x(r.high) - x(r.low)}%"></i><b style="left:${x(r.score)}%"></b></span><span>${pct(r.score)}</span></button>`).join("") +
    `<div class="axis"><span>dot = score, line = 95% interval</span><div><span>${pct(lo, 0)}</span><span>${pct((lo + hi) / 2, 0)}</span><span>${pct(hi, 0)}</span></div><span></span></div>`;
  $$(".row").forEach((el, i) => (el.onclick = () => { sel[slot] = i; paint(); setSlot(slot === "a" ? "b" : "a"); }));
  paint();
});
