/* Smart Calculator front end: collects input, calls the API, shows results.
   All maths happens on the server in the Python engine. */
(() => {
  "use strict";

  const MAX_LENGTH = 200;
  const HISTORY_KEY = "smartCalc.history";
  const THEME_KEY = "smartCalc.theme";
  const HISTORY_LIMIT = 50;

  const exprEl = document.getElementById("expression");
  const resultEl = document.getElementById("result");
  const keypad = document.getElementById("keypad");
  const historyList = document.getElementById("history-list");
  const historyEmpty = document.getElementById("history-empty");
  const clearHistoryBtn = document.getElementById("clear-history");
  const themeBtn = document.getElementById("theme-toggle");

  let expr = "";
  let justEvaluated = false;
  let history = [];

  /* ---------- storage helpers (may be unavailable) ---------- */
  function load(key, fallback) {
    try {
      const raw = localStorage.getItem(key);
      return raw === null ? fallback : JSON.parse(raw);
    } catch (e) {
      return fallback;
    }
  }
  function save(key, value) {
    try {
      localStorage.setItem(key, JSON.stringify(value));
    } catch (e) {
      /* ignore: storage is a convenience only */
    }
  }

  /* ---------- display ---------- */
  function pretty(text) {
    return text
      .replace(/sqrt\(/g, "\u221A(")
      .replace(/\*/g, "\u00D7")
      .replace(/\//g, "\u00F7")
      .replace(/-/g, "\u2212");
  }

  function render() {
    exprEl.textContent = expr ? pretty(expr) : "0";
    resultEl.textContent = "";
    resultEl.className = "result";
  }

  function showResult(text) {
    resultEl.textContent = text;
    resultEl.className = text.length > 12 ? "result long" : "result";
  }

  function showError(message) {
    resultEl.textContent = message;
    resultEl.className = "result error";
  }

  /* ---------- editing ---------- */
  function startsNewExpression(value) {
    return /^[0-9.(]/.test(value) || value.startsWith("sqrt");
  }

  function append(value) {
    if (justEvaluated) {
      if (startsNewExpression(value)) expr = "";
      justEvaluated = false;
    }
    if (expr.length + value.length > MAX_LENGTH) return;
    expr += value;
    render();
  }

  function clearAll() {
    expr = "";
    justEvaluated = false;
    render();
  }

  function deleteLast() {
    justEvaluated = false;
    expr = expr.endsWith("sqrt(") ? expr.slice(0, -5) : expr.slice(0, -1);
    render();
  }

  function wrap(prefix, suffix) {
    if (!expr) return;
    const next = prefix + expr + suffix;
    if (next.length > MAX_LENGTH) return;
    expr = next;
    justEvaluated = false;
    render();
  }

  /* ---------- calling the API ---------- */
  async function evaluate() {
    if (!expr) return;
    const sent = expr;
    try {
      const response = await fetch("/api/calculate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ expression: sent }),
      });
      const data = await response.json();
      if (!response.ok) {
        showError(data.error || "Something went wrong");
        return;
      }
      addHistory(sent, data.result);
      exprEl.textContent = pretty(sent) + " =";
      showResult(data.result);
      // Scientific notation (1E+30) cannot be typed back in, so start fresh.
      expr = data.result.includes("E") ? "" : data.result;
      justEvaluated = true;
    } catch (e) {
      showError("Cannot reach the server");
    }
  }

  /* ---------- history ---------- */
  function addHistory(expression, result) {
    history.unshift({ expression, result });
    history = history.slice(0, HISTORY_LIMIT);
    save(HISTORY_KEY, history);
    renderHistory();
  }

  function renderHistory() {
    historyList.textContent = "";
    history.forEach((item) => {
      const li = document.createElement("li");
      const top = document.createElement("div");
      top.className = "history-expr";
      top.textContent = pretty(item.expression);
      const bottom = document.createElement("div");
      bottom.className = "history-res";
      bottom.textContent = "= " + item.result;
      li.append(top, bottom);
      li.addEventListener("click", () => {
        expr = item.expression;
        justEvaluated = false;
        render();
      });
      historyList.appendChild(li);
    });
    historyEmpty.hidden = history.length > 0;
  }

  clearHistoryBtn.addEventListener("click", () => {
    history = [];
    save(HISTORY_KEY, history);
    renderHistory();
  });

  /* ---------- buttons ---------- */
  keypad.addEventListener("click", (event) => {
    const button = event.target.closest("button");
    if (!button) return;
    const { value, action } = button.dataset;
    if (value !== undefined) return append(value);
    if (action === "clear") return clearAll();
    if (action === "delete") return deleteLast();
    if (action === "equals") return evaluate();
    if (action === "reciprocal") return wrap("1/(", ")");
    if (action === "square") return wrap("(", ")^2");
  });

  /* ---------- keyboard ---------- */
  document.addEventListener("keydown", (event) => {
    if (event.ctrlKey || event.metaKey || event.altKey) return;
    const key = event.key;
    if (/^[0-9]$/.test(key) || "+-*/^().%".includes(key)) {
      event.preventDefault();
      append(key);
    } else if (key === "x" || key === "X") {
      event.preventDefault();
      append("*");
    } else if (key === "s" || key === "S") {
      event.preventDefault();
      append("sqrt(");
    } else if (key === "Enter" || key === "=") {
      event.preventDefault();
      evaluate();
    } else if (key === "Backspace") {
      event.preventDefault();
      deleteLast();
    } else if (key === "Escape") {
      event.preventDefault();
      clearAll();
    }
  });

  /* ---------- theme ---------- */
  function applyTheme(theme) {
    document.documentElement.dataset.theme = theme;
    themeBtn.textContent = theme === "dark" ? "Light" : "Dark";
  }

  themeBtn.addEventListener("click", () => {
    const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
    applyTheme(next);
    save(THEME_KEY, next);
  });

  /* ---------- start up ---------- */
  const prefersDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  applyTheme(load(THEME_KEY, prefersDark ? "dark" : "light"));
  history = load(HISTORY_KEY, []);
  if (!Array.isArray(history)) history = [];
  renderHistory();
  render();
})();
