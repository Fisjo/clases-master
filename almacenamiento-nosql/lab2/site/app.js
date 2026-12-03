// Visualizaciones del CV. Solo usan datos que están en el propio CV; sin librerías.

/* ---------- 1. Línea de tiempo ---------- */
(() => {
  const root = document.getElementById("timeline");
  if (!root) return;

  const now = new Date();
  const hoy = now.getFullYear() + now.getMonth() / 12;
  const INICIO = 2018, FIN = 2027.5;
  const pct = (y) => ((y - INICIO) / (FIN - INICIO)) * 100;

  const lanes = [
    { name: "Education", items: [
      { label: "American HS", from: 2018, to: 2020, dates: "2018 – 2020", title: "American High School Diploma", detail: "Academica International Studies. GPA 3.4." },
      { label: "Spanish HS", from: 2020, to: 2022, dates: "2020 – 2022", title: "Spanish High School Diploma (Sciences)", detail: "Colegio Gran Asociación. GPA 9.1 / 10." },
      { label: "BSc UPV", from: 2022, to: 2026, dates: "2022 – 2026", title: "BSc. in Computer Engineering", detail: "Universitat Politècnica de València." },
      { label: "MSc", from: 2026, to: 2027, dates: "2026 – 2027", title: "MSc. in Artificial Intelligence, Data and Cloud", detail: "EDEM Escuela de Empresarios." },
    ]},
    { name: "Tutoring", items: [
      { label: "Private tutor", from: 2022 + 8 / 12, to: hoy, dates: "Sep 2022 – Present", title: "Private tutor", detail: "10+ secondary and high school students: mathematics, physics and Cambridge English preparation." },
    ]},
    { name: "EY internship", items: [
      { label: "EY", from: 2025 + 6 / 12, to: 2025 + 9 / 12, outside: true, dates: "Jul 2025 – Oct 2025", title: "Intern, Tax & Quantitative Services, EY", detail: "15+ R&D&i projects across 5+ clients, each over €250,000." },
    ]},
    { name: "Quant", items: [
      { label: "Investment Club", from: 2025, to: hoy, dates: "2025 – Present", title: "Software Group, UPV Investment Club", detail: "Algorithmic trading strategies, portfolio risk models and quantitative finance competitions." },
    ]},
  ];

  const detalle = document.createElement("p");
  detalle.className = "viz-detail";
  detalle.setAttribute("aria-live", "polite");
  const mostrar = (it) => {
    detalle.innerHTML = `<strong></strong><span class="viz-muted"></span><span></span>`;
    const [t, d, x] = detalle.children;
    t.textContent = it.title; d.textContent = it.dates; x.textContent = it.detail;
  };

  const grid = document.createElement("div");
  grid.className = "tl";
  for (const lane of lanes) {
    const h = document.createElement("p");
    h.className = "tl-lane";
    h.textContent = lane.name;
    const track = document.createElement("div");
    track.className = "tl-track";
    for (const it of lane.items) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "tl-bar" + (it.outside ? " tl-out" : "");
      b.style.left = pct(it.from) + "%";
      b.style.width = pct(it.to) - pct(it.from) + "%";
      b.innerHTML = "<span></span>";
      b.firstChild.textContent = it.label;
      b.setAttribute("aria-label", `${it.title}, ${it.dates}`);
      for (const ev of ["mouseenter", "focus", "click"]) b.addEventListener(ev, () => mostrar(it));
      track.append(b);
    }
    grid.append(h, track);
  }

  const eje = document.createElement("div");
  eje.className = "tl-axis";
  eje.setAttribute("aria-hidden", "true");
  for (let y = INICIO; y <= 2027; y++) {
    const s = document.createElement("span");
    s.style.left = pct(y) + "%";
    s.textContent = y;
    eje.append(s);
  }
  const marca = document.createElement("div");
  marca.className = "tl-now";
  marca.style.left = pct(hoy) + "%";
  marca.setAttribute("aria-hidden", "true");
  grid.append(marca);

  mostrar(lanes[0].items[2]);
  root.append(grid, eje, detalle);
})();

/* ---------- 2. Ranking IMC Prosperity (eje logarítmico) ---------- */
(() => {
  const root = document.getElementById("rank");
  if (!root) return;

  const TOTAL = 18803, MI = 349;
  const k = Math.log10(TOTAL);
  const x2r = (x) => Math.max(1, Math.min(TOTAL, Math.round(10 ** (x * k))));
  const r2x = (r) => Math.log10(r) / k;
  const fmt = new Intl.NumberFormat("en-US");

  root.innerHTML = `
    <div class="rk-track" role="slider" tabindex="0" aria-label="Rank among 18,803 teams"
         aria-valuemin="1" aria-valuemax="${TOTAL}" aria-valuenow="${MI}">
      <div class="rk-ahead"></div>
      <div class="rk-me"></div>
      <div class="rk-cursor"></div>
    </div>
    <div class="rk-ticks" aria-hidden="true"></div>
    <p class="viz-detail" aria-live="polite"></p>`;

  const track = root.querySelector(".rk-track");
  const ahead = root.querySelector(".rk-ahead");
  const me = root.querySelector(".rk-me");
  const cursor = root.querySelector(".rk-cursor");
  const out = root.querySelector(".viz-detail");

  for (const r of [1, 10, 100, 1000, TOTAL]) {
    const t = document.createElement("span");
    t.style.left = r2x(r) * 100 + "%";
    t.textContent = fmt.format(r);
    root.querySelector(".rk-ticks").append(t);
  }
  me.style.left = r2x(MI) * 100 + "%";
  ahead.style.width = r2x(MI) * 100 + "%";

  const pinta = (rank) => {
    cursor.style.left = r2x(rank) * 100 + "%";
    track.setAttribute("aria-valuenow", rank);
    const top = (rank / TOTAL) * 100;
    const esMio = rank === MI;
    out.innerHTML = "<strong></strong><span></span>";
    out.firstChild.textContent = `Rank ${fmt.format(rank)}: top ${top < 10 ? top.toFixed(1) : Math.round(top)}%`;
    out.lastChild.textContent = esMio
      ? `${fmt.format(MI - 1)} teams ahead, ${fmt.format(TOTAL - MI)} behind. The axis is logarithmic: the first 349 ranks fill ${Math.round(r2x(MI) * 100)}% of it.`
      : `${fmt.format(rank - 1)} teams ahead, ${fmt.format(TOTAL - rank)} behind. Move along the axis to compare; 349 is the actual result.`;
  };
  const desdeRaton = (e) => {
    const b = track.getBoundingClientRect();
    pinta(x2r((e.clientX - b.left) / b.width));
  };
  track.addEventListener("pointermove", desdeRaton);
  track.addEventListener("pointerdown", desdeRaton);
  track.addEventListener("pointerleave", () => pinta(MI));
  track.addEventListener("keydown", (e) => {
    const cur = +track.getAttribute("aria-valuenow");
    const paso = { ArrowRight: 1.15, ArrowUp: 1.15, ArrowLeft: 1 / 1.15, ArrowDown: 1 / 1.15 }[e.key];
    if (e.key === "Home") pinta(1);
    else if (e.key === "End") pinta(TOTAL);
    else if (e.key === "Escape") pinta(MI);
    else if (paso) {
      const sig = Math.round(cur * paso);
      pinta(Math.max(1, Math.min(TOTAL, sig === cur ? cur + (paso > 1 ? 1 : -1) : sig)));
    }
    else return;
    e.preventDefault();
  });
  pinta(MI);
})();

/* ---------- 3. Pipeline de la tesis ---------- */
(() => {
  const root = document.getElementById("pipeline");
  if (!root) return;

  const pasos = [
    ["Universe", "500+ US equities.", "The whole study runs on a broad cross-section of US stocks, not a handful of tickers."],
    ["Features", "Vectorised feature engineering.", "Statistical features computed with vectorised operations (pandas, NumPy) so the full universe is processed at once."],
    ["Model", "XGBoost with walk-forward validation.", "The model is always trained on the past and tested on the period that follows, never on data it could have peeked at."],
    ["SHAP", "Interpretability.", "SHAP values show which features drive each prediction, so the model is not a black box."],
    ["Backtest", "Net Sharpe of 0.81 over 9 years out-of-sample.", "Returns are net of commissions and Amihud-based slippage, a cost that grows for illiquid stocks."],
    ["Robustness", "Bootstrap and permutation tests.", "Statistical tests check that the result is unlikely to be luck."],
  ];

  const lista = document.createElement("div");
  lista.className = "pp-steps";
  lista.setAttribute("role", "tablist");
  lista.setAttribute("aria-label", "Thesis pipeline");
  const panel = document.createElement("div");
  panel.className = "viz-detail";
  panel.setAttribute("role", "tabpanel");
  panel.setAttribute("aria-live", "polite");

  const botones = pasos.map(([nombre], i) => {
    const b = document.createElement("button");
    b.type = "button";
    b.role = "tab";
    b.className = "pp-step";
    b.textContent = nombre;
    b.addEventListener("click", () => activa(i));
    b.addEventListener("keydown", (e) => {
      const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!d) return;
      e.preventDefault();
      activa((i + d + pasos.length) % pasos.length, true);
    });
    lista.append(b);
    return b;
  });

  function activa(i, foco) {
    botones.forEach((b, j) => {
      b.setAttribute("aria-selected", j === i);
      b.tabIndex = j === i ? 0 : -1;
    });
    panel.innerHTML = "<strong></strong><span></span>";
    panel.firstChild.textContent = pasos[i][1];
    panel.lastChild.textContent = pasos[i][2];
    if (foco) botones[i].focus();
  }
  activa(4);
  root.append(lista, panel);
})();
