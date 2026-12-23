/* ATELIERS BIGATA : interactions (sans dependance) */
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const lang = document.documentElement.lang || "fr";
  const T = window.BIGATA_T[lang] || window.BIGATA_T.fr;
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const number = (n) => n.toLocaleString(lang === "en" ? "en-US" : lang === "ru" ? "ru-RU" : "fr-FR");

  /* ---------- Un seul ecouteur de defilement, une mesure par image ---------- */
  const onFrame = [];
  let queued = false;
  const tick = () => { queued = false; onFrame.forEach((f) => f()); };
  const ask = () => { if (!queued) { queued = true; requestAnimationFrame(tick); } };
  addEventListener("scroll", ask, { passive: true });
  addEventListener("resize", ask);

  /* ---------- En-tete et menu ---------- */
  const header = $(".site-header"), nav = $("#primary-nav"), toggle = $(".nav-toggle");
  onFrame.push(() => header.classList.toggle("solid", scrollY > 40 || nav.classList.contains("open")));
  const menu = (open) => {
    nav.classList.toggle("open", open);
    toggle.setAttribute("aria-expanded", open);
    document.body.style.overflow = open ? "hidden" : "";
    ask();
  };
  toggle.addEventListener("click", () => menu(!nav.classList.contains("open")));
  addEventListener("keydown", (e) => { if (e.key === "Escape" && nav.classList.contains("open")) { menu(false); toggle.focus(); } });
  matchMedia("(min-width: 1221px)").addEventListener("change", () => menu(false));

  /* ---------- Apparition et compteurs ---------- */
  const seen = new IntersectionObserver((entries) => entries.forEach((e) => {
    if (!e.isIntersecting) return;
    seen.unobserve(e.target);
    if (!e.target.dataset.count) return e.target.classList.add("in");
    if (calm) return;
    const el = e.target, end = +el.dataset.count, final = el.textContent, plus = final.includes("+") ? "+" : "", start = performance.now();
    el.style.minWidth = el.offsetWidth + "px";
    const step = (now) => {
      const p = clamp((now - start) / 1500, 0, 1);
      el.textContent = p < 1 ? number(Math.round(end * (1 - (1 - p) ** 4))) + plus : final;
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }), { rootMargin: "0px 0px -5% 0px" });
  $$("[data-reveal], [data-count]").forEach((el) => seen.observe(el));

  /* ---------- Hero : fondu entre photos ---------- */
  const hero = $("[data-hero]");
  if (hero) {
    const slides = $$(".hero-slides img", hero), caps = $$(".hero-caps span", hero), button = $("[data-pause]", hero);
    let at = 0, paused = calm, visible = true;
    const label = () => { button.classList.toggle("paused", paused); button.setAttribute("aria-label", paused ? T.play : T.pause); };
    const show = async (n) => {
      const img = slides[n];
      if (img.dataset.srcset) { img.srcset = img.dataset.srcset; delete img.dataset.srcset; }
      try { await img.decode(); } catch (e) { return; }
      slides[at].classList.remove("on"); caps[at].classList.remove("on");
      at = n;
      slides[at].classList.add("on"); caps[at].classList.add("on");
    };
    button.addEventListener("click", () => { paused = !paused; label(); });
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe(hero);
    setInterval(() => { if (!paused && visible && !document.hidden) show((at + 1) % slides.length); }, 6500);
    label();
  }

  /* ---------- Avion interactif ---------- */
  const plane = $("[data-plane]");
  if (plane) {
    const pins = $$(".pin", plane), names = $$("[data-pin]", plane), items = $$(".plane-item", plane);
    let touched = calm, at = 0, visible = false;
    const show = (n) => { at = n; [pins, names, items].forEach((list) => list.forEach((el, i) => el.classList.toggle("on", i === n))); pins.forEach((p, i) => p.setAttribute("aria-pressed", i === n)); };
    [pins, names].forEach((list) => list.forEach((el, i) => el.addEventListener("click", () => { touched = true; show(i); })));
    plane.addEventListener("pointerenter", () => { touched = true; });
    plane.addEventListener("focusin", () => { touched = true; });
    $(".plane-info", plane).removeAttribute("aria-live");
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { threshold: 0.5 }).observe(plane);
    setInterval(() => { if (!touched && visible && !document.hidden) show((at + 1) % pins.length); }, 5000);
    show(0);
  }

  /* ---------- Voyage de la piece : pilote par le defilement ---------- */
  const journey = $("[data-journey]");
  if (journey && !calm && innerHeight > 540) {
    journey.classList.add("live");
    const steps = $$("li", journey), states = $$(".journey-states span", journey), bars = $$(".journey-bars i", journey), gauge = $(".gauge", journey);
    let target = 0, shown = 0, active = -1, running = false;
    const draw = () => {
      shown += (target - shown) * 0.14;
      if (Math.abs(target - shown) < 0.0008) shown = target;
      gauge.style.setProperty("--p", shown.toFixed(4));
      running = shown !== target;
      if (running) requestAnimationFrame(draw);
    };
    onFrame.push(() => {
      const box = journey.getBoundingClientRect();
      if (box.bottom < -200 || box.top > innerHeight + 200) return;
      const p = clamp(-box.top / (box.height - innerHeight), 0, 1), n = Math.min(3, Math.floor(p * 4));
      bars.forEach((b, i) => b.style.setProperty("--f", clamp(p * 4 - i, 0, 1) * 100 + "%"));
      target = clamp(p * 1.06, 0.03, 1);
      if (!running) { running = true; requestAnimationFrame(draw); }
      if (n === active) return;
      active = n;
      steps.forEach((s, i) => { s.classList.toggle("on", i === n); s.classList.toggle("past", i < n); });
      states.forEach((s, i) => s.classList.toggle("on", i === n));
    });
    new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { $$("img", journey).forEach((i) => { i.loading = "eager"; }); o.disconnect(); } }, { rootMargin: "900px" }).observe(journey);
  }

  /* ---------- Galeries ---------- */
  $$("[data-film]").forEach((film) => {
    const track = $(".film-track", film), bar = $(".film-bar i", film), figures = $$("figure", film);
    const room = () => track.scrollWidth - track.clientWidth;
    const paint = () => { const w = clamp(track.clientWidth / track.scrollWidth, 0.1, 1); bar.style.width = w * 100 + "%"; bar.style.transform = `translateX(${(room() > 1 ? track.scrollLeft / room() : 0) * (1 / w - 1) * 100}%)`; $(".film-nav", film).hidden = room() < 4; };
    track.addEventListener("scroll", () => requestAnimationFrame(paint), { passive: true });
    addEventListener("resize", paint); paint();
    const move = (d) => track.scrollBy({ left: d * (figures[0].offsetWidth + 20), behavior: calm ? "auto" : "smooth" });
    $("[data-prev]", film).addEventListener("click", () => move(-1));
    $("[data-next]", film).addEventListener("click", () => move(1));
    let from = null, moved = false;
    track.addEventListener("pointerdown", (e) => { if (e.pointerType === "mouse" && e.button === 0) { from = { x: e.clientX, left: track.scrollLeft }; moved = false; } });
    addEventListener("pointermove", (e) => { if (!from) return; const d = e.clientX - from.x; if (Math.abs(d) > 6) { moved = true; track.classList.add("drag"); } if (moved) track.scrollLeft = from.left - d; });
    addEventListener("pointerup", () => { from = null; track.classList.remove("drag"); });
    figures.forEach((f, i) => $("[data-zoom]", f).addEventListener("click", () => { if (!moved) zoom(figures, i); moved = false; }));
  });
  function zoom(figures, i) {
    const box = document.createElement("dialog");
    box.className = "zoom";
    box.innerHTML = `<img alt=""><p></p><button type="button" class="z-prev" aria-label="${T.before}">‹</button><button type="button" class="z-next" aria-label="${T.after}">›</button><button type="button" class="z-close" aria-label="${T.close}">×</button>`;
    const set = (n) => { i = (n + figures.length) % figures.length; const src = $("img", figures[i]); $("img", box).src = src.currentSrc || src.src; $("img", box).alt = src.alt; $("p", box).textContent = $("figcaption", figures[i]).textContent; };
    box.addEventListener("click", (e) => { if (e.target.closest(".z-prev")) set(i - 1); else if (e.target.closest(".z-next")) set(i + 1); else if (e.target.tagName !== "IMG") box.close(); });
    box.addEventListener("keydown", (e) => { if (e.key === "ArrowLeft") set(i - 1); if (e.key === "ArrowRight") set(i + 1); });
    box.addEventListener("close", () => { box.remove(); $("[data-zoom]", figures[i]).focus({ preventScroll: true }); });
    document.body.append(box); set(i); box.showModal();
  }

  /* ---------- Recherche de references ---------- */
  const squash = (s) => String(s).toLowerCase().normalize("NFD").replace(/[^a-z0-9]/g, "");
  $$("[data-table]").forEach((box) => {
    const cap = box.dataset.table === "capabilities", per = matchMedia("(max-width: 860px)").matches ? Math.min(8, +box.dataset.perPage) : +box.dataset.perPage, contact = box.dataset.href;
    const body = $("tbody", box), input = $("[data-search]", box), filters = $$("[data-filter]", box), count = $("[data-count-results]", box), pager = $("[data-pager]", box), empty = $("[data-empty]", box), scroll = $(".table-scroll", box);
    let data = null, page = 1, loading = null;
    const row = (r) => {
      const q = `<a class="ask" href="${contact}?intent=${cap ? "capabilities" : "spare-parts"}&amp;pn=${encodeURIComponent(r[0])}">${T.ask}</a>`;
      const cells = cap ? [esc(r[2]), `${T.family[r[3]]} <small>ATA ${r[3]}</small>`, T.work[r[5]] || esc(r[5]), `EASA ${esc(r[4])}<br>FAA ${esc(r[6])}`, q] : [r[2], `<span class="state state--${r[3].toLowerCase()}">${T.state[r[3]]}</span>`, q];
      return `<tr><td><b class="pn">${esc(r[0])}</b></td><td>${esc(r[1])}</td>${cells.map((c) => `<td>${c}</td>`).join("")}</tr>`;
    };
    const load = () => loading || (loading = fetch(box.dataset.src).then((r) => r.json()).then((d) => {
      data = d.map((r) => { r.key = squash(r[0]); r.text = squash(r[1] + (cap ? r[2] + T.family[r[3]] : "")); return r; });
      const fill = $("[data-fill]", box);
      if (fill) [...new Set(d.map((r) => r[2]))].sort((a, b) => a.localeCompare(b)).forEach((o) => fill.add(new Option(o, o)));
      render();
    }).catch(() => { loading = null; }));
    const render = () => {
      if (!data) return load();
      const words = input.value.trim().split(/\s+/).map(squash).filter(Boolean), whole = squash(input.value);
      let rows = data.filter((r) => filters.every((f) => !f.value || String(r[+f.dataset.filter]) === f.value) && (!whole || r.key.includes(whole) || words.every((w) => r.key.includes(w) || r.text.includes(w))));
      if (whole) rows = rows.map((r) => [r.key === whole ? 0 : r.key.startsWith(whole) ? 1 : r.key.includes(whole) ? 2 : 3, r]).sort((a, b) => a[0] - b[0]).map((x) => x[1]);
      const pages = Math.max(1, Math.ceil(rows.length / per));
      page = clamp(page, 1, pages);
      body.innerHTML = rows.slice((page - 1) * per, page * per).map(row).join("");
      count.textContent = lang === "ru" && rows.length !== 1 ? `${T.many} ${number(rows.length)}` : `${number(rows.length)} ${rows.length === 1 ? T.one : T.many}`;
      empty.hidden = rows.length > 0; scroll.hidden = !rows.length;
      pager.innerHTML = pages < 2 ? "" : `<button type="button" data-go="-1"${page === 1 ? " disabled" : ""}>${T.prev}</button><span>${T.page} ${page} / ${number(pages)}</span><button type="button" data-go="1"${page === pages ? " disabled" : ""}>${T.next}</button>`;
      const a = $("a", empty); a.href = `${contact}?intent=${cap ? "capabilities" : "spare-parts"}${input.value.trim() ? "&pn=" + encodeURIComponent(input.value.trim()) : ""}`;
    };
    let wait;
    input.addEventListener("input", () => { clearTimeout(wait); wait = setTimeout(() => { page = 1; render(); }, 90); });
    filters.forEach((f) => f.addEventListener("change", () => { page = 1; render(); }));
    pager.addEventListener("click", (e) => { const b = e.target.closest("[data-go]"); if (!b) return; page += +b.dataset.go; render(); if (box.getBoundingClientRect().top < 0) box.scrollIntoView({ behavior: calm ? "auto" : "smooth" }); });
    const q = new URLSearchParams(location.search).get("q");
    if (q) input.value = q;
    new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { load(); o.disconnect(); } }, { rootMargin: "700px" }).observe(box);
  });

  /* ---------- Contact : prepare un e-mail ---------- */
  const form = $("[data-contact]");
  if (form) {
    const params = new URLSearchParams(location.search), status = $("[data-form-status]", form);
    const pick = $(`[name="intent"][value="${CSS.escape(params.get("intent") || "")}"]`, form);
    if (pick) pick.checked = true;
    if (params.get("pn")) form.pn.value = params.get("pn");
    const sync = () => $$("[data-only]", form).forEach((el) => { el.hidden = !el.dataset.only.split(" ").includes(form.intent.value); });
    form.addEventListener("change", sync); sync();
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const topic = $("[name=intent]:checked + span", form).textContent, ref = $("[data-only~=capabilities]", form).hidden ? "" : form.pn.value.trim();
      const lines = ["name", "company", "email", "phone"].map((k) => form[k].value.trim() && `${T.f[k]} : ${form[k].value.trim()}`).concat(ref && `${T.f.pn} : ${ref}`).filter(Boolean);
      location.href = `mailto:customer.support@bigata.net?subject=${encodeURIComponent(`${T.subject} : ${topic}${ref ? ", " + ref : ""}`)}&body=${encodeURIComponent(form.message.value.trim() + "\n\n" + lines.join("\n"))}`;
      status.textContent = T.ready; status.classList.add("ok");
    });
  }
  tick();
})();
