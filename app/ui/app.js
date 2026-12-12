// NEXUS dashboard: an Obsidian-style view of the trading vault.
// Every value from the server is inserted as text (never as HTML).

const S = {
  token: sessionStorage.getItem("nexus.token") || "",
  uid: sessionStorage.getItem("nexus.uid") || "",
  notes: new Map(),
  tabs: JSON.parse(localStorageGet("nexus.tabs") || '["home"]'),
  active: localStorageGet("nexus.active") || "home",
  rtab: "links",
  closed: new Set(JSON.parse(localStorageGet("nexus.closed") || '["Trades","Signals"]')),
  live: [],
  ws: null,
  wsOn: false,
  refreshedAt: null,
  graphs: [],
};

function localStorageGet(k) { try { return localStorage.getItem(k); } catch { return null; } }
function localStorageSet(k, v) { try { localStorage.setItem(k, v); } catch { /* private mode */ } }

// ------------------------------------------------------------------ helpers
const $ = (sel) => document.querySelector(sel);
function h(tag, attrs = {}, ...kids) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k === "class") el.className = v;
    else if (k === "style") el.style.cssText = v;   // via CSSOM: allowed by the page's CSP
    else if (k === "on") for (const [ev, fn] of Object.entries(v)) el.addEventListener(ev, fn);
    else if (k === "dataset") Object.assign(el.dataset, v);
    else el.setAttribute(k, v === true ? "" : v);
  }
  for (const c of kids.flat(Infinity)) {
    if (c == null || c === false) continue;
    el.append(c instanceof Node ? c : document.createTextNode(String(c)));
  }
  return el;
}
// replaceChildren() would print arrays as "a,b" and null as "null": flatten and drop empties first.
function fill(el, ...kids) { el.replaceChildren(...kids.flat(Infinity).filter((k) => k != null && k !== false)); }
function toast(msg, kind = "") {
  const t = h("div", { class: `toast ${kind}` }, msg);
  $("#toasts").append(t);
  setTimeout(() => t.remove(), 4500);
}
const TYPE_COLORS = { home: "#8a7cf7", approvals: "#e0b341", positions: "#5aa9e6", risk: "#ef5d5d", audit: "#999",
  strategy: "#a99cff", backtest: "#e08a41", signal: "#e0b341", trade: "#4fbf7f", symbol: "#5aa9e6", day: "#c678dd",
  us: "#3fb6a8", us_plan: "#3fb6a8", us_backtest: "#e08a41", remittances: "#b0b36a" };
const FOLDERS = ["Days", "Trades", "Signals", "Stocks", "Strategies", "Backtests", "US plans", "US backtests"];
const PINNED = ["home", "approvals", "positions", "risk", "us", "remittances", "audit", "settings"];

async function api(path, opts = {}) {
  const res = await fetch(path, {
    ...opts,
    headers: { "Content-Type": "application/json", ...(S.token ? { Authorization: `Bearer ${S.token}` } : {}), ...(opts.headers || {}) },
  });
  if (res.status === 401) { logout(false); throw new Error("Please sign in again"); }
  if (!res.ok) {
    let detail = `Error ${res.status}`;
    try { const j = await res.json(); detail = typeof j.detail === "string" ? j.detail : JSON.stringify(j.detail); } catch { /* not json */ }
    throw new Error(detail);
  }
  return res.headers.get("content-type")?.includes("json") ? res.json() : res.blob();
}

// ------------------------------------------------------------------ login
let registering = false;
function showLogin() {
  $("#app").hidden = true;
  $("#login").hidden = false;
  $("#login-email").focus();
}
$("#login-toggle").addEventListener("click", () => {
  registering = !registering;
  $("#login-submit").textContent = registering ? "Create account" : "Sign in";
  $("#login-toggle").textContent = registering ? "I already have an account" : "First time here? Create the owner account";
  $("#login-hint").textContent = registering ? "Only the first account can be created on this server." : "Sign in to your trading vault.";
  $("#login-password").autocomplete = registering ? "new-password" : "current-password";
});
$("#login-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  $("#login-error").textContent = "";
  try {
    const body = JSON.stringify({ email: $("#login-email").value, password: $("#login-password").value });
    const r = await api(`/api/auth/${registering ? "register" : "login"}`, { method: "POST", body });
    S.token = r.token; S.uid = r.user_id;
    sessionStorage.setItem("nexus.token", S.token); sessionStorage.setItem("nexus.uid", S.uid);
    $("#login-password").value = "";
    start();
  } catch (err) { $("#login-error").textContent = err.message; }
});
function logout(say = true) {
  S.token = ""; S.uid = "";
  sessionStorage.removeItem("nexus.token"); sessionStorage.removeItem("nexus.uid");
  if (S.ws) { S.ws.onclose = null; S.ws.close(); S.ws = null; }
  if (say) toast("Signed out");
  showLogin();
}

// ------------------------------------------------------------------ data
async function refresh(quiet = true) {
  try {
    const { notes } = await api(`/api/vault/${S.uid}`);
    S.notes = new Map(notes.map((n) => [n.id, n]));
    S.refreshedAt = new Date();
    renderTree(); renderTabs();
    // The settings page holds forms: a background refresh must never wipe what is being typed.
    if (!(S.active === "settings" && $("#view .settings-page"))) renderView();
    renderRight(); renderStatus();
    if (!quiet) toast("Refreshed");
  } catch (err) { toast(err.message, "bad"); }
}
let refreshTimer = null;
function refreshSoon() { clearTimeout(refreshTimer); refreshTimer = setTimeout(() => refresh(), 600); }

function connect() {
  if (S.ws) return;
  const proto = location.protocol === "https:" ? "wss" : "ws";
  const ws = new WebSocket(`${proto}://${location.host}/ws/${encodeURIComponent(S.uid)}?token=${encodeURIComponent(S.token)}`);
  S.ws = ws;
  ws.onopen = () => { S.wsOn = true; renderStatus(); };
  ws.onclose = () => { S.wsOn = false; S.ws = null; renderStatus(); if (S.token) setTimeout(connect, 3000); };
  ws.onmessage = (m) => {
    let msg; try { msg = JSON.parse(m.data); } catch { return; }
    const { event, data } = msg;
    if (event === "reasoning_step") {
      S.live.unshift({ ...data, at: new Date() }); S.live = S.live.slice(0, 200);
      if (S.rtab === "live") renderRight();
      return;
    }
    if (event === "tick") return;
    if (event === "awaiting_approval") toast(`Approval needed: ${data.action} ${data.symbol} ×${data.qty}`);
    if (event === "trade_closed") toast(`${data.symbol} closed (${data.reason}): net ₹${Number(data.net_pnl).toLocaleString("en-IN")}`, data.net_pnl >= 0 ? "good" : "bad");
    if (event === "risk_halted") toast("Trading halted", "bad");
    if (event === "agent_error") toast((data.problems || [data.message]).join("; "), "bad");
    if (event === "approval_result") toast(data.message, data.ok ? "good" : "bad");
    refreshSoon();
  };
}

// ------------------------------------------------------------------ tree
function noteTitle(id) { return id === "settings" ? "Settings" : S.notes.get(id)?.title || id; }
function renderTree() {
  const q = $("#filter").value.trim().toLowerCase();
  const tree = $("#tree");
  tree.replaceChildren();
  for (const id of PINNED) {
    if (id !== "settings" && !S.notes.has(id)) continue;
    const n = S.notes.get(id) || { type: "settings" };
    if (q && !noteTitle(id).toLowerCase().includes(q)) continue;
    tree.append(treeItem(id, noteTitle(id), n.type));
  }
  const byFolder = {};
  for (const n of S.notes.values()) if (n.folder) (byFolder[n.folder] ||= []).push(n);
  for (const f of FOLDERS) {
    let items = byFolder[f] || [];
    if (q) items = items.filter((n) => n.title.toLowerCase().includes(q));
    if (q && !items.length) continue;
    items.sort((a, b) => (f === "Stocks" || f === "Strategies" ? a.title.localeCompare(b.title) : b.title.localeCompare(a.title)));
    if (f === "Trades" || f === "Signals") items.sort((a, b) => (b.props.Time || b.props.Opened || "").localeCompare(a.props.Time || a.props.Opened || ""));
    const closed = S.closed.has(f) && !q;
    const head = h("div", { class: `t-item t-folder${closed ? " closed" : ""}`, role: "treeitem", "aria-expanded": String(!closed),
      on: { click: () => { closed ? S.closed.delete(f) : S.closed.add(f); localStorageSet("nexus.closed", JSON.stringify([...S.closed])); renderTree(); } } },
      h("span", { class: "caret" }, "▾"), f, h("span", { class: "cnt" }, items.length));
    tree.append(head);
    if (!closed) tree.append(h("div", { class: "t-children" }, items.slice(0, 300).map((n) => treeItem(n.id, n.title.replace(/^Day /, ""), n.type))));
  }
}
function treeItem(id, title, type) {
  return h("div", { class: `t-item${id === S.active ? " on" : ""}`, role: "treeitem", title,
    on: { click: () => { open(id); $("#left").classList.remove("open"); } } },
    h("span", { class: "t-dot", style: `background:${TYPE_COLORS[type] || "#777"}` }), title);
}
$("#filter").addEventListener("input", renderTree);

// ------------------------------------------------------------------ tabs
function open(id, newTab = false) {
  if (!S.tabs.includes(id)) {
    if (newTab || !S.tabs.length) S.tabs.push(id);
    else S.tabs[S.tabs.indexOf(S.active) >= 0 ? S.tabs.indexOf(S.active) : 0] = id;
  }
  S.active = id;
  saveTabs();
  renderTree(); renderTabs(); renderView(); renderRight();
  $("#view").scrollTop = 0;
}
function closeTab(id) {
  const i = S.tabs.indexOf(id);
  if (i < 0) return;
  S.tabs.splice(i, 1);
  if (!S.tabs.length) S.tabs = ["home"];
  if (S.active === id) S.active = S.tabs[Math.max(0, i - 1)];
  saveTabs(); renderTabs(); renderView(); renderRight(); renderTree();
}
function saveTabs() { localStorageSet("nexus.tabs", JSON.stringify(S.tabs)); localStorageSet("nexus.active", S.active); }
function renderTabs() {
  const bar = $("#tabs");
  const menu = bar.querySelector(".mobile-only");
  bar.replaceChildren(menu);
  for (const id of S.tabs) {
    bar.append(h("div", { class: `tab${id === S.active ? " on" : ""}`, role: "tab", "aria-selected": String(id === S.active),
      on: { click: () => open(id), auxclick: (e) => { if (e.button === 1) closeTab(id); } } },
      h("span", {}, id === "graph" ? "Graph view" : noteTitle(id)),
      h("button", { class: "x", "aria-label": "Close tab", on: { click: (e) => { e.stopPropagation(); closeTab(id); } } }, "×")));
  }
  bar.append(h("button", { class: "icon-btn", title: "New tab", "aria-label": "New tab", on: { click: () => { S.tabs.push("home"); open("home"); } } }, "+"));
}

// ------------------------------------------------------------------ note view
function il(id, text) {
  return h("a", { class: "il", href: "#", on: { click: (e) => { e.preventDefault(); open(id, e.metaKey || e.ctrlKey); } } }, text ?? noteTitle(id));
}
function value(v) {
  if (v && typeof v === "object" && !Array.isArray(v) && "link" in v) return S.notes.has(v.link) ? il(v.link, v.text) : v.text;
  if (Array.isArray(v)) return v.length ? v.flatMap((x, i) => (i ? [", ", value(x)] : [value(x)])) : "—";
  if (v === "" || v == null) return h("span", { class: "muted" }, "—");
  const s = String(v);
  if (/^(PASSED|pass|yes|intact|running|closed|executed)$/.test(s)) return h("span", { class: "pill good" }, s);
  if (/^(FAILED|FAIL|YES.*|BROKEN.*|rejected|cancelled)$/.test(s)) return h("span", { class: "pill bad" }, s);
  if (/^(pending|entry_placed|open|stopped|expired|skipped)$/.test(s)) return h("span", { class: "pill warn" }, s);
  if (/^-₹/.test(s)) return h("span", { class: "neg num" }, s);
  return s;
}
function propsBlock(props) {
  const entries = Object.entries(props || {});
  if (!entries.length) return null;
  return h("div", { class: "props" }, entries.map(([k, v]) => h("div", { class: "prop" }, h("div", { class: "k" }, k), h("div", { class: "v" }, value(v)))));
}

function renderView() {
  const view = $("#view");
  S.graphs = S.graphs.filter((g) => g.canvas.isConnected);
  if (S.active === "graph") return renderGraphView(view);
  if (S.active === "settings") return renderSettings(view);
  const n = S.notes.get(S.active);
  if (!n) { view.replaceChildren(h("div", { class: "note" }, h("h1", {}, "Not found"), h("p", { class: "muted" }, "This note no longer exists."))); return; }
  const kids = [];
  kids.push(h("div", { class: "crumb" }, n.folder ? `${n.folder} / ` : "", n.type));
  kids.push(h("h1", {}, n.title));
  if (n.id === "home") kids.push(homeActions());
  if (n.id === "us" || n.id === "remittances") kids.push(h("div", { class: "actions" }, h("button", { class: "btn", on: { click: openUsSettings } }, "US settings…")));
  if (n.type === "strategy" || n.folder === "Backtests") kids.push(h("div", { class: "actions" }, h("button", { class: "btn", on: { click: backtestDialog } }, "Run a backtest…")));
  kids.push(propsBlock(n.props));
  for (const sec of n.sections) kids.push(section(sec));
  fill(view, h("article", { class: "note" }, kids));
}
function homeActions() {
  const running = S.notes.get("home")?.props.Agent === "running";
  return h("div", { class: "actions" },
    running ? h("button", { class: "btn", on: { click: () => agent("stop") } }, "Stop agent")
            : h("button", { class: "btn primary", on: { click: () => agent("start") } }, "Start agent"),
    h("button", { class: "btn", on: { click: backtestDialog } }, "Run a backtest…"),
    h("button", { class: "btn", on: { click: () => open("settings", true) } }, "Settings"),
    h("button", { class: "btn danger", on: { click: killDialog } }, "Kill switch"));
}
function section(sec) {
  const out = [h("h2", {}, sec.heading)];
  if (sec.kind === "text") out.push(h("p", {}, sec.text || "—"));
  else if (sec.kind === "props") out.push(propsBlock(sec.props) || h("p", { class: "muted" }, "—"));
  else if (sec.kind === "list") out.push(sec.items.length ? h("ul", { class: "l" }, sec.items.map((i) => h("li", {}, value(i)))) : h("p", { class: "muted" }, "None yet."));
  else if (sec.kind === "table") {
    out.push(sec.rows.length ? h("div", { class: "tbl-wrap" }, h("table", { class: "t" },
      h("thead", {}, h("tr", {}, sec.columns.map((c) => h("th", {}, c)))),
      h("tbody", {}, sec.rows.map((r) => h("tr", {}, r.map((c) => h("td", {}, value(c)))))))) : h("p", { class: "muted" }, "None yet."));
  } else if (sec.kind === "approvals") {
    if (!sec.items.length) out.push(h("p", { class: "muted" }, "Nothing is waiting. New signals appear here and as a notification."));
    for (const a of sec.items) {
      out.push(h("div", { class: "card" },
        h("div", { class: "head" }, h("span", {}, `${a.action} ${a.symbol} ×${a.qty}`), h("span", { class: "muted num" }, `waiting ${a.age ?? 0}s`)),
        h("div", { class: "kv" }, h("span", {}, "Entry ", h("b", {}, `₹${a.entry}`)), h("span", {}, "Stop ", h("b", {}, `₹${a.sl}`)),
          h("span", {}, "Target ", h("b", {}, `₹${a.target}`)), h("span", {}, "Value ", h("b", {}, `₹${Math.round(a.qty * a.entry).toLocaleString("en-IN")}`))),
        h("div", { class: "why" }, a.reasoning || ""),
        h("div", { class: "actions" },
          h("button", { class: "btn good", on: { click: () => decide("approve", a.id) } }, "Approve"),
          h("button", { class: "btn", on: { click: () => decide("reject", a.id) } }, "Reject"),
          a.id ? il(`signal/${a.id}`, "Open signal") : null)));
    }
  } else if (sec.kind === "us_plan") {
    const waiting = sec.status === "awaiting_approval";
    out.push(h("div", { class: `callout${sec.status === "blocked" || sec.status === "failed" ? " danger" : ""}` },
      waiting ? `Orders go in as market-on-close about 20 minutes before the ${sec.session_date} close (${sec.mode}) if you approve.`
        : sec.note || sec.status));
    if (waiting || sec.status === "approved") {
      out.push(h("div", { class: "actions" },
        waiting ? h("button", { class: "btn good", on: { click: () => usDecide("approve", sec.id) } }, "Approve plan") : null,
        h("button", { class: "btn", on: { click: () => usDecide("reject", sec.id) } }, waiting ? "Reject" : "Cancel (reject)")));
    }
  } else if (sec.kind === "kill") {
    const halted = S.notes.get("risk")?.props.Halted === "YES";
    out.push(h("div", { class: `callout${halted ? " danger" : ""}` }, halted
      ? "New orders are stopped. Exits, stop-losses and the square-off keep working. Resume only when you know why it stopped."
      : "The kill switch stops all new orders at once and keeps them stopped after a restart."));
    out.push(h("div", { class: "actions" },
      h("button", { class: "btn danger", on: { click: killDialog } }, "Kill switch…"),
      halted ? h("button", { class: "btn", on: { click: resume } }, "Resume trading") : null));
  }
  return out;
}

// ------------------------------------------------------------------ actions
async function agent(what) {
  try { await api(`/api/agents/${what}/${S.uid}`, { method: "POST", body: "{}" }); toast(what === "start" ? "Agent started" : "Agent stopped", "good"); }
  catch (err) { toast(err.message, "bad"); }
  refresh();
}
async function decide(what, id) {
  try {
    const r = await api(`/api/agents/${what}/${S.uid}`, { method: "POST", body: JSON.stringify({ signal_id: id }) });
    toast(r.message || (what === "approve" ? "Approved" : "Rejected"), "good");
  } catch (err) { toast(err.message, "bad"); }
  refresh();
}
async function usDecide(what, id) {
  try {
    const r = await api(`/api/us/plans/${S.uid}/${encodeURIComponent(id)}/${what}`, { method: "POST", body: "{}" });
    toast(r.message || (what === "approve" ? "Plan approved" : "Plan rejected"), "good");
  } catch (err) { toast(err.message, "bad"); }
  refresh();
}
function modal(children) {
  const box = $("#modal-box");
  fill(box, children);
  $("#modal").hidden = false;
  box.querySelector("input, button")?.focus();
}
function closeModal() { $("#modal").hidden = true; }
$("#modal").addEventListener("click", (e) => { if (e.target.id === "modal") closeModal(); });
function killDialog() {
  const reason = h("input", { value: "Kill switch pressed", maxlength: "300", "aria-label": "Reason" });
  const flatten = h("input", { type: "checkbox" });
  modal([h("h3", {}, "Kill switch"),
    h("p", { class: "muted" }, "Stops all new orders now, drops waiting approvals and cancels unfilled entries. Stays on after a restart."),
    h("form", { class: "f", on: { submit: async (e) => { e.preventDefault(); await kill(reason.value, flatten.checked); } } },
      h("label", {}, "Reason", reason),
      h("label", { style: "display:flex;gap:8px;align-items:center" }, flatten, "Also close the agent's open positions now"),
      h("div", { class: "actions" }, h("button", { class: "btn danger", type: "submit" }, "Stop trading"),
        h("button", { class: "btn", type: "button", on: { click: closeModal } }, "Cancel")))]);
}
async function kill(reason, flatten) {
  try { await api(`/api/risk/kill/${S.uid}`, { method: "POST", body: JSON.stringify({ reason, flatten }) }); toast("Trading halted", "bad"); }
  catch (err) { toast(err.message, "bad"); }
  closeModal(); refresh();
}
async function resume() {
  if (!confirm("Resume trading? New orders will be allowed again.")) return;
  try { await api(`/api/risk/resume/${S.uid}`, { method: "POST", body: "{}" }); toast("Trading resumed", "good"); }
  catch (err) { toast(err.message, "bad"); }
  refresh();
}
function backtestDialog() {
  const today = new Date();
  const iso = (d) => d.toISOString().slice(0, 10);
  const start = h("input", { type: "date", value: iso(new Date(today.getTime() - 180 * 864e5)) });
  const end = h("input", { type: "date", value: iso(new Date(today.getTime() - 864e5)) });
  const syms = h("input", { placeholder: "Empty: your watchlist (up to 5)" });
  const wf = h("input", { type: "checkbox", checked: true });
  const go = h("button", { class: "btn primary", type: "submit" }, "Run");
  modal([h("h3", {}, "Run a backtest and validation"),
    h("p", { class: "muted" }, "Downloads 5-minute candles from Kite (cached), replays the rule with your limits and charges, then runs the walk-forward and Monte Carlo checks. Up to 200 days."),
    h("form", { class: "f", on: { submit: async (e) => {
      e.preventDefault(); go.disabled = true; go.textContent = "Running… (can take a minute)";
      try {
        const body = { start: start.value, end: end.value, walk_forward: wf.checked,
          symbols: syms.value.split(",").map((s) => s.trim().toUpperCase()).filter(Boolean) };
        const r = await api(`/api/backtest/${S.uid}`, { method: "POST", body: JSON.stringify(body) });
        closeModal(); await refresh(); open(`backtest/${r.id}`, true);
        toast(`Backtest ${r.validation.passed ? "PASSED" : "FAILED"} validation`, r.validation.passed ? "good" : "bad");
      } catch (err) { toast(err.message, "bad"); go.disabled = false; go.textContent = "Run"; }
    } } },
      h("fieldset", {}, h("label", {}, "From", start), h("label", {}, "To", end), h("label", {}, "Stocks (comma-separated)", syms),
        h("label", { style: "display:flex;gap:8px;align-items:center" }, wf, "Walk-forward (needed to pass)")),
      h("div", { class: "actions" }, go, h("button", { class: "btn", type: "button", on: { click: closeModal } }, "Cancel")))]);
}
async function exportVault() {
  try {
    const blob = await api(`/api/vault/${S.uid}/export`);
    const a = h("a", { href: URL.createObjectURL(blob), download: "nexus-vault.zip" });
    document.body.append(a); a.click(); a.remove();
    toast("Vault exported: unzip it and open the NEXUS folder in Obsidian", "good");
  } catch (err) { toast(err.message, "bad"); }
}

// ------------------------------------------------------------------ settings
const SETTING_FIELDS = [
  ["Broker and AI keys (saved encrypted; leave empty to keep the saved one)", [
    ["kite_api_key", "Kite API key", "password"], ["kite_access_token", "Kite access token (new every day)", "password"],
    ["anthropic_key", "Anthropic API key (AI mode only)", "password"], ["news_api_key", "NewsAPI key (optional)", "password"]]],
  ["Trading", [
    ["watchlist", "Watchlist (NSE symbols, comma-separated)", "text"], ["trade_mode", "Mode", ["paper", "live"]],
    ["approval_mode", "Approval", ["always", "semi", "auto"]], ["signal_source", "Signals from", ["rules", "ai"]],
    ["semi_auto_max_order_value", "Semi: auto up to ₹", "number"], ["live_auto_confirmed", "Allow automatic live orders (needs a PASSED validation)", "checkbox"]]],
  ["Risk", [
    ["capital", "Capital ₹", "number"], ["risk_per_trade_pct", "Risk per trade %", "number"], ["max_capital", "Max per position ₹", "number"],
    ["max_daily_loss", "Max daily loss ₹", "number"], ["max_positions", "Max open positions", "number"],
    ["max_portfolio_drawdown_pct", "Halt at drawdown % of capital", "number"], ["last_entry_time", "Last entry (IST)", "text"],
    ["squareoff_time", "Square-off (IST)", "text"]]],
];
async function renderSettings(view) {
  view.replaceChildren(h("div", { class: "note" }, h("h1", {}, "Settings"), h("p", { class: "muted" }, "Loading…")));
  let saved;
  try { saved = await api(`/api/users/keys/${S.uid}`); } catch (err) { toast(err.message, "bad"); return; }
  if (S.active !== "settings") return;
  const st = saved.settings || {};
  const inputs = {};
  const sets = SETTING_FIELDS.map(([legend, fields]) => h("fieldset", {}, h("legend", {}, legend), fields.map(([key, label, type]) => {
    let input;
    if (Array.isArray(type)) input = h("select", {}, type.map((o) => h("option", { value: o, selected: (st[key] ?? type[0]) === o }, o)));
    else if (type === "checkbox") input = h("input", { type: "checkbox", checked: !!st[key] });
    else if (type === "password") input = h("input", { type: "password", autocomplete: "off", placeholder: saved[key] ? "saved ✓" : "not saved" });
    else input = h("input", { type, step: "any", value: key === "watchlist" ? (st.watchlist || []).join(", ") : (st[key] ?? "") });
    inputs[key] = [input, type];
    return type === "checkbox" ? h("label", { style: "display:flex;gap:8px;align-items:center" }, input, label) : h("label", {}, label, input);
  })));
  const form = h("form", { class: "f", on: { submit: async (e) => {
    e.preventDefault();
    const body = { ...st };
    for (const [key, [input, type]] of Object.entries(inputs)) {
      if (type === "password") { if (input.value) body[key] = input.value; continue; }
      if (type === "checkbox") body[key] = input.checked;
      else if (type === "number") body[key] = Number(input.value);
      else if (key === "watchlist") body[key] = input.value.split(",").map((s) => s.trim().toUpperCase()).filter(Boolean);
      else body[key] = input.value;
    }
    try {
      await api(`/api/users/keys/${S.uid}`, { method: "POST", body: JSON.stringify(body) }); toast("Settings saved", "good");
      for (const [input, type] of Object.values(inputs)) if (type === "password" && input.value) { input.value = ""; input.placeholder = "saved ✓"; }
      refresh();
    }
    catch (err) { toast(err.message, "bad"); }
  } } }, sets, h("div", { class: "actions" }, h("button", { class: "btn primary", type: "submit" }, "Save settings")));
  const us = h("div", { id: "us-settings" }, h("p", { class: "muted" }, "Loading US settings…"));
  view.replaceChildren(h("div", { class: "note settings-page" }, h("h1", {}, "Settings"),
    h("h2", {}, "India (Zerodha)"),
    h("div", { class: "callout" }, "Changing the strategy or watchlist needs a new validation before any automatic live orders."), form,
    h("h2", { id: "us" }, "US portfolio (Interactive Brokers)"), us));
  renderUsSettings(us);
}

// ------------------------------------------------------------------ US settings
function openUsSettings() {
  open("settings", true);
  let tries = 0;
  const jump = () => { const el = $("#us"); if (el) el.scrollIntoView({ block: "start" }); else if (++tries < 20) setTimeout(jump, 150); };
  setTimeout(jump, 50);
}
const US_DEFAULT_ETFS = "SPY, QQQ, IWM, EFA, EEM, TLT, IEF, GLD, DBC, VNQ, IBIT, ETHA";
const US_PORTS = { paper: 4002, live: 4001 };
async function renderUsSettings(box) {
  let got;
  try { got = await api(`/api/us/settings/${S.uid}`); } catch (err) { fill(box, h("p", { class: "muted" }, err.message)); return; }
  if (!box.isConnected) return;
  const st = got.settings, p = st.params || {}, caps = p.group_caps || {};
  const num = (v, attrs = {}) => h("input", { type: "number", step: "any", value: v ?? "", ...attrs });
  const pct = (v) => (v == null ? "" : +(v * 100).toFixed(2));
  const f = {
    enabled: h("input", { type: "checkbox", checked: st.us_enabled }),
    mode: h("select", {}, ["paper", "live"].map((o) => h("option", { value: o, selected: st.mode === o }, o))),
    approval: h("select", {}, [["always", "I approve each plan"], ["auto", "Automatic"]].map(([v, t]) => h("option", { value: v, selected: st.approval === v }, t))),
    liveAuto: h("input", { type: "checkbox", checked: st.live_auto_confirmed }),
    host: h("input", { value: st.ibkr_host, maxlength: "100" }),
    port: num(st.ibkr_port, { min: "1", max: "65535", step: "1" }),
    client: num(st.ibkr_client_id, { min: "0", max: "999", step: "1" }),
    account: h("input", { value: st.ibkr_account, maxlength: "20", placeholder: "optional, e.g. DU1234567" }),
    symbols: h("input", { value: (st.symbols || []).join(", "), placeholder: US_DEFAULT_ETFS }),
    sma: num(p.sma_days, { min: "20", max: "400", step: "1" }),
    mom: num(p.momentum_days, { min: "20", max: "504", step: "1" }),
    vol: num(p.vol_days, { min: "20", max: "252", step: "1" }),
    tvol: num(pct(p.target_vol), { min: "2", max: "30" }),
    maxw: num(pct(p.max_weight), { min: "5", max: "100" }),
    band: num(pct(p.rebalance_band), { min: "0.5", max: "20" }),
    every: num(p.rebalance_every, { min: "1", max: "63", step: "1" }),
    crypto: num(pct(caps.crypto), { min: "0", max: "100" }), equity: num(pct(caps.equity), { min: "0", max: "100" }),
    bonds: num(pct(caps.bonds), { min: "0", max: "100" }), real: num(pct(caps.real), { min: "0", max: "100" }),
    park: h("input", { type: "checkbox", checked: st.park_cash }),
    buffer: num(st.cash_buffer_pct, { min: "0", max: "10" }),
  };
  const lab = (text, input) => h("label", {}, text, input);
  const tick = (input, text) => h("label", { class: "tick" }, input, text);
  const status = h("div", { class: "callout", "aria-live": "polite" },
    st.us_enabled ? `Switched on (${st.mode}). ${got.running ? "The daily cycle is running." : "The daily cycle is not running."}`
      : "Switched off: no plans are made and nothing is placed.");
  const liveRow = tick(f.liveAuto, "Allow automatic approval in live (also needs a PASSED US backtest for these settings)");
  const showLive = () => { liveRow.hidden = !(f.mode.value === "live" && f.approval.value === "auto"); };
  f.mode.addEventListener("change", () => {
    const other = f.mode.value === "live" ? "paper" : "live";
    if (Number(f.port.value) === US_PORTS[other]) f.port.value = US_PORTS[f.mode.value];
    showLive();
  });
  f.approval.addEventListener("change", showLive);
  showLive();

  function body() {
    const n = (el) => Number(el.value);
    const errs = [];
    const need = (el, name) => { if (el.value === "" || !el.checkValidity()) errs.push(`${name}: ${el.validationMessage || "needed"}`); };
    [[f.port, "Port"], [f.client, "Client id"], [f.sma, "Trend average"], [f.mom, "Momentum"], [f.vol, "Volatility window"],
      [f.tvol, "Target volatility"], [f.maxw, "Max per ETF"], [f.band, "Band"], [f.every, "Rebalance every"],
      [f.crypto, "Crypto cap"], [f.equity, "Equity cap"], [f.bonds, "Bonds cap"], [f.real, "Real assets cap"], [f.buffer, "Cash buffer"]]
      .forEach(([el, name]) => need(el, name));
    const symbols = f.symbols.value.split(",").map((x) => x.trim().toUpperCase()).filter(Boolean);
    const bad = symbols.filter((x) => !/^[A-Z][A-Z.]{0,7}$/.test(x));
    if (bad.length) errs.push(`Not a ticker: ${bad.join(", ")}`);
    if (errs.length) throw new Error(errs.join(" · "));
    return {
      us_enabled: f.enabled.checked, mode: f.mode.value, approval: f.approval.value,
      live_auto_confirmed: f.mode.value === "live" && f.approval.value === "auto" && f.liveAuto.checked,
      ibkr_host: f.host.value.trim(), ibkr_port: n(f.port), ibkr_client_id: n(f.client), ibkr_account: f.account.value.trim().toUpperCase(),
      symbols, park_cash: f.park.checked, cash_buffer_pct: n(f.buffer),
      params: { sma_days: n(f.sma), momentum_days: n(f.mom), vol_days: n(f.vol), target_vol: n(f.tvol) / 100,
        max_weight: n(f.maxw) / 100, rebalance_band: n(f.band) / 100, rebalance_every: n(f.every),
        group_caps: { crypto: n(f.crypto) / 100, equity: n(f.equity) / 100, bonds: n(f.bonds) / 100, real: n(f.real) / 100 } },
    };
  }
  async function save(b) {
    try {
      const r = await api(`/api/us/settings/${S.uid}`, { method: "POST", body: JSON.stringify(b) });
      toast(r.settings.us_enabled ? `US settings saved · ${r.settings.mode} · daily cycle ${r.running ? "running" : "stopped"}` : "US settings saved · switched off", "good");
      refresh(); renderUsSettings(box);
    } catch (err) { toast(err.message, "bad"); }
  }
  function liveDialog(b) {
    const typed = h("input", { "aria-label": "Type LIVE to confirm", autocomplete: "off" });
    const go = h("button", { class: "btn danger", type: "submit", disabled: true }, "Switch to live");
    typed.addEventListener("input", () => { go.disabled = typed.value.trim() !== "LIVE"; });
    modal([h("h3", {}, "Switch the US portfolio to live?"),
      h("p", {}, "Orders will go to your real IBKR account with real money. IB Gateway must be logged in to the live account (port 4001), and the account must be a cash account funded under LRS."),
      h("form", { class: "f", on: { submit: async (e) => { e.preventDefault(); if (typed.value.trim() !== "LIVE") return; closeModal(); await save({ ...b, confirm_live: true }); } } },
        h("label", {}, "Type LIVE to confirm", typed),
        h("div", { class: "actions" }, go, h("button", { class: "btn", type: "button", on: { click: closeModal } }, "Cancel")))]);
  }
  const form = h("form", { class: "f", on: { submit: async (e) => {
    e.preventDefault();
    let b;
    try { b = body(); } catch (err) { toast(err.message, "bad"); return; }
    if (b.mode === "live" && st.mode !== "live") { liveDialog(b); return; }
    await save(b);
  } } },
    h("fieldset", {}, h("legend", {}, "Switch and mode"),
      tick(f.enabled, "Run the daily cycle (plan after the US close, orders before the next close)"),
      lab("Mode", f.mode), lab("Approval", f.approval), liveRow,
      h("p", { class: "hint" }, "Start in paper. Switching to live asks you to type LIVE.")),
    h("fieldset", {}, h("legend", {}, "IB Gateway connection"),
      lab("Host", f.host), lab("Port", f.port), lab("Client id", f.client), lab("Account id", f.account),
      h("p", { class: "hint" }, "IB Gateway: paper 4002, live 4001 (TWS: 7497 / 7496). Your IBKR password goes only into IB Gateway, never here. The host must be this machine or your private network.")),
    h("fieldset", {}, h("legend", {}, "ETFs"),
      h("label", { class: "wide" }, "Tickers, comma-separated (empty = default list)", f.symbols),
      h("p", { class: "hint" }, "Known groups: equity SPY QQQ IWM EFA EEM · bonds TLT IEF · real GLD DBC VNQ · crypto IBIT ETHA. Other tickers count as equity. Idle cash goes into SGOV.")),
    h("fieldset", {}, h("legend", {}, "Strategy"),
      lab("Trend average (days)", f.sma), lab("Momentum look-back (days)", f.mom), lab("Volatility window (days)", f.vol),
      lab("Target volatility % a year", f.tvol), lab("Max per ETF %", f.maxw), lab("Rebalance band %", f.band),
      lab("Rebalance every (trading days)", f.every),
      h("p", { class: "hint" }, "Changing any of these changes the settings id: run a new US backtest before automatic live approval.")),
    h("fieldset", {}, h("legend", {}, "Group caps (% of the portfolio)"),
      lab("Crypto", f.crypto), lab("Equity", f.equity), lab("Bonds", f.bonds), lab("Real assets", f.real)),
    h("fieldset", {}, h("legend", {}, "Cash"),
      tick(f.park, "Keep idle cash in SGOV (T-bills)"), lab("Cash buffer %", f.buffer)),
    h("div", { class: "actions" },
      h("button", { class: "btn primary", type: "submit" }, "Save US settings"),
      h("button", { class: "btn", type: "button", on: { click: testIbkr } }, "Test connection"),
      h("button", { class: "btn", type: "button", on: { click: () => usBacktest("ibkr") } }, "Backtest (IBKR prices)"),
      h("button", { class: "btn", type: "button", on: { click: () => usBacktest("cache") } }, "Backtest (saved prices)")));
  const result = h("div", { "aria-live": "polite" });

  async function testIbkr() {
    fill(result, h("p", { class: "muted" }, "Connecting to IB Gateway… (uses the saved settings)"));
    try {
      const r = await api(`/api/us/test/${S.uid}`, { method: "POST", body: "{}" });
      if (!r.ok && r.error) { fill(result, h("div", { class: "callout danger" }, r.error)); return; }
      const pos = Object.entries(r.positions || {});
      fill(result, h("div", { class: `callout${r.ok ? "" : " danger"}` },
        r.ok ? `Connected to ${r.account} (${r.mode}). Nothing was placed.` : r.problem),
        h("div", { class: "kv" }, h("span", {}, "Account value ", h("b", {}, usd(r.nav))), h("span", {}, "Cash ", h("b", {}, usd(r.cash))),
          h("span", {}, "Holdings ", h("b", {}, pos.length ? pos.map(([k, v]) => `${k} ${v.qty}`).join(", ") : "none"))));
    } catch (err) { fill(result, h("div", { class: "callout danger" }, err.message)); }
  }
  async function usBacktest(source) {
    fill(result, h("p", { class: "muted" }, "Running the US backtest on the saved settings… this can take a minute."));
    try {
      const r = await api(`/api/us/backtest/${S.uid}`, { method: "POST", body: JSON.stringify({ source }) });
      const sm = r.summary || {};
      fill(result, h("div", { class: `callout${r.validation.passed ? "" : " danger"}` },
        `${r.validation.passed ? "PASSED" : "FAILED"} · ${r.first_day} to ${r.last_day} · yearly ${sm.cagr_pct}% · Sharpe ${sm.sharpe} · worst fall ${sm.max_drawdown_pct}%`),
        r.missing_symbols?.length ? h("p", { class: "muted" }, `No prices for: ${r.missing_symbols.join(", ")}`) : null,
        h("button", { class: "btn link", type: "button", on: { click: async () => { await refresh(); open(`us-backtest/${r.id}`); } } }, "Open the backtest note"));
      refresh();
    } catch (err) { fill(result, h("div", { class: "callout danger" }, err.message)); }
  }

  const rDate = h("input", { type: "date", max: new Date().toISOString().slice(0, 10), required: true });
  const rUsd = num("", { min: "0.01", required: true }), rInr = num("", { min: "0" });
  const rBank = h("input", { maxlength: "80" }), rNote = h("input", { maxlength: "300" });
  const rem = h("form", { class: "f", on: { submit: async (e) => {
    e.preventDefault();
    if (!rDate.value || !(Number(rUsd.value) > 0)) { toast("Date and USD amount are needed", "bad"); return; }
    try {
      const r = await api(`/api/us/remittances/${S.uid}`, { method: "POST", body: JSON.stringify({
        date: rDate.value, amount_usd: Number(rUsd.value), amount_inr: Number(rInr.value || 0), bank: rBank.value, note: rNote.value }) });
      toast(r.warning || "Remittance saved", r.warning ? "bad" : "good");
      [rUsd, rInr, rBank, rNote].forEach((x) => { x.value = ""; });
      refresh();
    } catch (err) { toast(err.message, "bad"); }
  } } },
    h("fieldset", {}, h("legend", {}, "Add a remittance (LRS)"),
      lab("Date", rDate), lab("Amount USD", rUsd), lab("Amount INR (from the bank advice)", rInr), lab("Bank", rBank), lab("Note", rNote),
      h("p", { class: "hint" }, "Counts towards USD 250,000 per financial year (April–March). See the Remittances (LRS) note.")),
    h("div", { class: "actions" }, h("button", { class: "btn", type: "submit" }, "Add remittance")));

  fill(box, status, form, result, rem);
}
function usd(x) { return x == null ? "—" : (x < 0 ? "-$" : "$") + Math.abs(x).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }

// ------------------------------------------------------------------ right pane
document.querySelectorAll("[data-rtab]").forEach((b) => b.addEventListener("click", () => {
  S.rtab = b.dataset.rtab;
  document.querySelectorAll("[data-rtab]").forEach((x) => x.classList.toggle("on", x === b));
  renderRight();
}));
function renderRight() {
  const pane = $("#rpane");
  const n = S.notes.get(S.active);
  if (S.rtab === "live") {
    fill(pane, S.live.length ? S.live.map((l) => h("div", { class: "live-line" },
      h("time", {}, l.at.toLocaleTimeString()), h("span", { class: `tag ${l.type}` }, l.label), l.text))
      : h("p", { class: "muted" }, "The agent's steps appear here while it runs."));
    return;
  }
  if (!n) { pane.replaceChildren(h("p", { class: "muted" }, "Open a note to see its links.")); return; }
  if (S.rtab === "graph") {
    const wrap = h("div", { class: "local-graph" });
    fill(pane, h("h3", {}, "Linked within 2 steps"), wrap);
    const ids = new Set([n.id]);
    for (let d = 0; d < 2; d++) for (const id of [...ids]) { const x = S.notes.get(id); if (x) [...x.links, ...x.backlinks].forEach((y) => ids.add(y)); }
    graph(wrap, [...ids].slice(0, 160), n.id);
    return;
  }
  const ref = (id) => h("a", { class: "ref", on: { click: () => open(id) } }, noteTitle(id), h("small", {}, S.notes.get(id)?.folder || ""));
  fill(pane,
    h("h3", {}, `Backlinks (${n.backlinks.length})`), n.backlinks.length ? n.backlinks.slice(0, 200).map(ref) : h("p", { class: "muted" }, "Nothing links here yet."),
    h("h3", {}, `Outgoing links (${n.links.length})`), n.links.length ? n.links.slice(0, 200).map(ref) : h("p", { class: "muted" }, "No links."));
}

// ------------------------------------------------------------------ graph
function renderGraphView(view) {
  const wrap = h("div", { class: "graph-wrap" });
  const types = [...new Set([...S.notes.values()].map((n) => n.type))];
  wrap.append(h("div", { class: "graph-legend" }, types.map((t) => h("span", {}, h("span", { class: "t-dot", style: `background:${TYPE_COLORS[t] || "#777"}` }), t))));
  view.replaceChildren(wrap);
  graph(wrap, [...S.notes.keys()].slice(0, 900), S.notes.has("home") ? "home" : null);
}
function graph(container, ids, focus) {
  const canvas = h("canvas", { class: "graph", role: "img", "aria-label": "Graph of linked notes" });
  container.prepend(canvas);
  const set = new Set(ids);
  const nodes = ids.map((id, i) => {
    const a = (i / ids.length) * Math.PI * 2, r = 80 + 140 * Math.random();
    return { id, x: Math.cos(a) * r, y: Math.sin(a) * r, vx: 0, vy: 0, deg: 0 };
  });
  const index = new Map(nodes.map((n, i) => [n.id, i]));
  const edges = [];
  for (const n of nodes) for (const t of S.notes.get(n.id)?.links || []) if (set.has(t)) { edges.push([index.get(n.id), index.get(t)]); }
  for (const [a, b] of edges) { nodes[a].deg++; nodes[b].deg++; }
  const g = { canvas, nodes, edges, scale: 1, ox: 0, oy: 0, hover: -1, focus, alpha: 1 };
  S.graphs.push(g);
  const dpr = window.devicePixelRatio || 1;
  function resize() { const r = canvas.getBoundingClientRect(); canvas.width = r.width * dpr; canvas.height = r.height * dpr; }
  resize();
  new ResizeObserver(resize).observe(canvas);
  function step() {
    if (!canvas.isConnected) return;
    if (g.alpha > 0.02) {
      const k = 30;
      for (let i = 0; i < nodes.length; i++) {
        const a = nodes[i];
        for (let j = i + 1; j < nodes.length; j++) {
          const b = nodes[j]; let dx = a.x - b.x, dy = a.y - b.y; let d2 = dx * dx + dy * dy || 0.01;
          if (d2 > 90000) continue;
          const f = (k * k) / d2 * g.alpha; a.vx += dx * f * 0.05; a.vy += dy * f * 0.05; b.vx -= dx * f * 0.05; b.vy -= dy * f * 0.05;
        }
        a.vx -= a.x * 0.002 * g.alpha; a.vy -= a.y * 0.002 * g.alpha;
      }
      for (const [i, j] of edges) {
        const a = nodes[i], b = nodes[j]; const dx = b.x - a.x, dy = b.y - a.y; const d = Math.sqrt(dx * dx + dy * dy) || 1;
        const f = (d - 60) * 0.02 * g.alpha; a.vx += dx / d * f; a.vy += dy / d * f; b.vx -= dx / d * f; b.vy -= dy / d * f;
      }
      for (const n of nodes) { n.x += n.vx; n.y += n.vy; n.vx *= 0.6; n.vy *= 0.6; }
      g.alpha *= 0.985;
    }
    draw(g); requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
  const toWorld = (e) => { const r = canvas.getBoundingClientRect(); return [(e.clientX - r.left - r.width / 2 - g.ox) / g.scale, (e.clientY - r.top - r.height / 2 - g.oy) / g.scale]; };
  const hit = (e) => { const [x, y] = toWorld(e); let best = -1, bd = 1e9;
    nodes.forEach((n, i) => { const d = (n.x - x) ** 2 + (n.y - y) ** 2; const r = radius(n) + 4 / g.scale; if (d < r * r && d < bd) { bd = d; best = i; } }); return best; };
  let drag = null;
  canvas.addEventListener("pointerdown", (e) => { drag = { x: e.clientX, y: e.clientY, ox: g.ox, oy: g.oy, moved: false }; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener("pointermove", (e) => {
    if (drag) { const dx = e.clientX - drag.x, dy = e.clientY - drag.y; if (Math.abs(dx) + Math.abs(dy) > 3) drag.moved = true; g.ox = drag.ox + dx; g.oy = drag.oy + dy; }
    else g.hover = hit(e);
  });
  canvas.addEventListener("pointerup", (e) => { if (drag && !drag.moved) { const i = hit(e); if (i >= 0) open(nodes[i].id); } drag = null; });
  canvas.addEventListener("wheel", (e) => { e.preventDefault(); g.scale = Math.min(4, Math.max(0.2, g.scale * (e.deltaY < 0 ? 1.1 : 0.9))); }, { passive: false });
}
function radius(n) { return 3 + Math.min(9, Math.sqrt(n.deg) * 1.6); }
function draw(g) {
  const c = g.canvas, ctx = c.getContext("2d"), dpr = window.devicePixelRatio || 1;
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, c.width, c.height);
  ctx.setTransform(dpr * g.scale, 0, 0, dpr * g.scale, dpr * (c.width / dpr / 2 + g.ox), dpr * (c.height / dpr / 2 + g.oy));
  const hl = new Set();
  const center = g.hover >= 0 ? g.hover : g.nodes.findIndex((n) => n.id === g.focus);
  if (center >= 0) { hl.add(center); for (const [a, b] of g.edges) { if (a === center) hl.add(b); if (b === center) hl.add(a); } }
  ctx.lineWidth = 1 / g.scale;
  for (const [a, b] of g.edges) {
    const on = center >= 0 && (a === center || b === center);
    ctx.strokeStyle = on ? "rgba(169,156,255,.8)" : "rgba(255,255,255,.09)";
    ctx.beginPath(); ctx.moveTo(g.nodes[a].x, g.nodes[a].y); ctx.lineTo(g.nodes[b].x, g.nodes[b].y); ctx.stroke();
  }
  g.nodes.forEach((n, i) => {
    const note = S.notes.get(n.id);
    ctx.globalAlpha = center < 0 || hl.has(i) ? 1 : 0.35;
    ctx.fillStyle = TYPE_COLORS[note?.type] || "#888";
    ctx.beginPath(); ctx.arc(n.x, n.y, radius(n), 0, Math.PI * 2); ctx.fill();
    if (n.id === g.focus) { ctx.strokeStyle = "#fff"; ctx.lineWidth = 1.5 / g.scale; ctx.stroke(); ctx.lineWidth = 1 / g.scale; }
    if (hl.has(i) || g.scale > 1.6 || n.deg > 8) {
      ctx.fillStyle = "#dcddde"; ctx.font = `${11 / g.scale}px Inter, system-ui, sans-serif`; ctx.textAlign = "center";
      const t = noteTitle(n.id); ctx.fillText(t.length > 34 ? t.slice(0, 33) + "…" : t, n.x, n.y + radius(n) + 12 / g.scale);
    }
  });
  ctx.globalAlpha = 1;
}

// ------------------------------------------------------------------ status bar
function renderStatus() {
  const home = S.notes.get("home")?.props || {};
  const halted = String(home["Trading halted"] || "").startsWith("YES");
  const pending = Number(home["Waiting for approval"] || 0);
  const badge = $("#badge-approvals");
  badge.hidden = !pending; badge.textContent = pending;
  fill($("#status"),
    h("span", {}, h("span", { class: `dot${S.wsOn ? " on" : ""}` }), S.wsOn ? "live" : "offline"),
    halted ? h("span", { class: "halted" }, "TRADING HALTED") : null,
    h("span", {}, `Agent: ${home.Agent || "—"}`),
    h("span", { class: "opt" }, `Mode: ${home.Mode || "—"} · ${home.Approval || "—"}`),
    h("span", {}, `Today: ${home["P&L today"] || "—"}`),
    h("span", { class: "opt" }, `Open: ${home["Open positions"] ?? "—"}`),
    h("span", { class: "spacer" }),
    h("span", { class: "opt" }, S.refreshedAt ? `Updated ${S.refreshedAt.toLocaleTimeString()}` : ""));
}

// ------------------------------------------------------------------ commands & palette
const COMMANDS = [
  ["Open Home", () => open("home")], ["Open graph view", () => open("graph", true)], ["Open approvals", () => open("approvals")],
  ["Open settings", () => open("settings", true)], ["Open US settings", openUsSettings], ["Start agent", () => agent("start")], ["Stop agent", () => agent("stop")],
  ["Kill switch…", killDialog], ["Resume trading", resume], ["Run a backtest…", backtestDialog],
  ["Export as Obsidian vault", exportVault], ["Refresh", () => refresh(false)], ["Sign out", () => logout()],
];
function run(cmd) {
  ({ home: () => open("home"), palette: openPalette, graph: () => open("graph", true), approvals: () => open("approvals"),
    settings: () => open("settings", true), export: exportVault, refresh: () => refresh(false), kill: killDialog, logout: () => logout(),
    "open-left": () => $("#left").classList.add("open"), "close-left": () => $("#left").classList.remove("open") })[cmd]?.();
}
document.querySelectorAll("[data-cmd]").forEach((b) => b.addEventListener("click", () => run(b.dataset.cmd)));
let palItems = [], palSel = 0;
function openPalette() { $("#palette").hidden = false; $("#palette-input").value = ""; renderPalette(); $("#palette-input").focus(); }
function closePalette() { $("#palette").hidden = true; }
function renderPalette() {
  const q = $("#palette-input").value.trim().toLowerCase();
  const score = (t) => { t = t.toLowerCase(); if (!q) return 1; if (t.includes(q)) return 2 + (t.startsWith(q) ? 1 : 0); let i = 0; for (const ch of t) if (ch === q[i]) i++; return i === q.length ? 1 : 0; };
  const cmds = COMMANDS.map(([t, fn]) => { const s = score(t); return { t, sub: "command", fn, s: s ? s + 0.5 : 0 }; });
  const notes = [...S.notes.values()].map((n) => ({ t: n.title, sub: n.folder || n.type, fn: () => open(n.id), s: score(n.title) }));
  palItems = [...cmds, ...notes].filter((x) => x.s > 0).sort((a, b) => b.s - a.s).slice(0, 40);
  palSel = 0;
  $("#palette-list").replaceChildren(...palItems.map((it, i) => h("li", { class: i === palSel ? "on" : "", role: "option",
    on: { click: () => { closePalette(); it.fn(); } } }, h("span", {}, it.t), h("small", {}, it.sub))));
}
$("#palette-input").addEventListener("input", renderPalette);
$("#palette-input").addEventListener("keydown", (e) => {
  if (e.key === "ArrowDown" || e.key === "ArrowUp") {
    e.preventDefault(); palSel = (palSel + (e.key === "ArrowDown" ? 1 : -1) + palItems.length) % Math.max(1, palItems.length);
    [...$("#palette-list").children].forEach((li, i) => li.classList.toggle("on", i === palSel));
    $("#palette-list").children[palSel]?.scrollIntoView({ block: "nearest" });
  } else if (e.key === "Enter") {
    // Without preventDefault the same Enter press would submit a dialog the command opens (e.g. the kill switch).
    e.preventDefault();
    const it = palItems[palSel]; closePalette();
    if (it) setTimeout(it.fn, 0);
  }
});
$("#palette").addEventListener("click", (e) => { if (e.target.id === "palette") closePalette(); });
document.addEventListener("keydown", (e) => {
  const mod = e.ctrlKey || e.metaKey;
  if (e.key === "Escape") { closePalette(); closeModal(); $("#left").classList.remove("open"); }
  if (!S.token) return;
  if (mod && (e.key === "p" || e.key === "k")) { e.preventDefault(); openPalette(); }
  else if (mod && e.key === "g") { e.preventDefault(); open("graph", true); }
  else if (mod && e.key === "h") { e.preventDefault(); open("home"); }
  else if (mod && e.key === "r") { e.preventDefault(); refresh(false); }
});

// ------------------------------------------------------------------ boot
function start() {
  $("#login").hidden = true;
  $("#app").hidden = false;
  if (!S.tabs.length) S.tabs = ["home"];
  if (!S.tabs.includes(S.active)) S.active = S.tabs[0];
  refresh();
  connect();
  clearInterval(S.timer);
  S.timer = setInterval(() => { if (S.token) refresh(); }, 30000);
}
if (S.token && S.uid) start(); else showLogin();
