/* =========================================================
   ATELIERS BIGATA / interactions (vanilla, no deps)
   ========================================================= */
(function () {
  "use strict";

  /* ---------- i18n helper (falls back to given text) ---------- */
  function T(key, fb) {
    var api = window.BigataI18n;
    if (!api) return fb;
    var v = api.tr(key, api.lang());
    return v != null ? v : fb;
  }

  /* ---------- Mobile nav ---------- */
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.getElementById("primary-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
      document.body.style.overflow = open ? "hidden" : "";
    });
    nav.querySelectorAll("a").forEach((a) =>
      a.addEventListener("click", () => {
        nav.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        document.body.style.overflow = "";
      })
    );
  }

  /* ---------- Reveal on scroll ---------- */
  const revealEls = document.querySelectorAll("[data-reveal]");
  if (revealEls.length) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.classList.add("in");
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -8% 0px" }
    );
    revealEls.forEach((el) => io.observe(el));
  }

  /* ---------- Animated counters ---------- */
  const counters = document.querySelectorAll("[data-count]");
  if (counters.length) {
    const run = (el) => {
      const target = parseFloat(el.dataset.count);
      const suffix = el.dataset.suffix || "";
      const plain = el.hasAttribute("data-plain");
      const format = (n) => (plain ? String(n) : n.toLocaleString("en-US"));
      const dur = 1400;
      const start = performance.now();
      const step = (now) => {
        const p = Math.min((now - start) / dur, 1);
        const eased = 1 - Math.pow(1 - p, 3);
        el.textContent = format(Math.round(target * eased)) + suffix;
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };
    const io2 = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            run(e.target);
            io2.unobserve(e.target);
          }
        });
      },
      { threshold: 0.5 }
    );
    counters.forEach((c) => io2.observe(c));
  }

  /* ---------- Sticky quote button ---------- */
  const sticky = document.querySelector(".sticky-quote");
  if (sticky) {
    const onScroll = () => {
      if (window.scrollY > 700) sticky.classList.add("show");
      else sticky.classList.remove("show");
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ---------- Contact tabs ---------- */
  const tablist = document.querySelector("[data-tabs]");
  if (tablist) {
    const tabs = tablist.querySelectorAll(".tab");
    const panels = document.querySelectorAll("[data-panel]");
    const select = (id) => {
      tabs.forEach((t) => t.setAttribute("aria-selected", String(t.dataset.tab === id)));
      panels.forEach((p) => (p.hidden = p.dataset.panel !== id));
    };
    tabs.forEach((t) => t.addEventListener("click", () => select(t.dataset.tab)));
    const initial = new URLSearchParams(location.search).get("intent");
    if (initial && [...tabs].some((t) => t.dataset.tab === initial)) select(initial);
  }

  /* =========================================================
     Searchable data tables (capabilities / inventory)
     ========================================================= */
  async function initTable(cfg) {
    const root = document.getElementById(cfg.rootId);
    if (!root) return;
    // Walk up to the module container that also holds the search field and controls.
    let box = root;
    while (box && !box.querySelector("[data-search]")) box = box.parentElement;
    box = box || root.parentElement;
    const tbody = root.querySelector("tbody");
    const searchInput = box.querySelector("[data-search]");
    const filters = box.querySelectorAll("[data-filter]");
    const countEl = box.querySelector("[data-count-results]");
    const pager = box.querySelector("[data-pager]");
    const empty = box.querySelector("[data-empty]");
    const perPage = cfg.perPage || 12;
    let page = 1;
    let data = [];

    try {
      const res = await fetch(cfg.src);
      data = await res.json();
    } catch (e) {
      if (empty) empty.hidden = false;
      return;
    }

    const norm = (s) => (s || "").toString().toLowerCase();

    function filtered() {
      const q = norm(searchInput && searchInput.value.trim());
      const active = {};
      filters.forEach((f) => {
        if (f.value) active[f.dataset.filter] = f.value;
      });
      return data.filter((row) => {
        for (const k in active) if (row[k] !== active[k]) return false;
        if (!q) return true;
        return cfg.searchKeys.some((k) => norm(row[k]).includes(q));
      });
    }

    function render() {
      const rows = filtered();
      const pages = Math.max(1, Math.ceil(rows.length / perPage));
      if (page > pages) page = pages;
      const slice = rows.slice((page - 1) * perPage, page * perPage);

      tbody.innerHTML = slice.map(cfg.rowTpl).join("");
      if (countEl) countEl.textContent = rows.length + " " + T(rows.length === 1 ? cfg.unitKey : cfg.unitKeyPlural, rows.length === 1 ? cfg.unit : cfg.unitPlural);
      if (empty) empty.hidden = rows.length !== 0;
      root.hidden = rows.length === 0;

      if (pager) {
        if (pages <= 1) {
          pager.innerHTML = "";
        } else {
          let html = `<button ${page === 1 ? "disabled" : ""} data-go="prev" aria-label="Previous page">${T("tbl.prev", "Prev")}</button>`;
          const win = 5;
          let s = Math.max(1, page - 2);
          let e = Math.min(pages, s + win - 1);
          s = Math.max(1, e - win + 1);
          for (let i = s; i <= e; i++)
            html += `<button data-go="${i}" ${i === page ? 'aria-current="true"' : ""}>${i}</button>`;
          html += `<button ${page === pages ? "disabled" : ""} data-go="next" aria-label="Next page">${T("tbl.next", "Next")}</button>`;
          pager.innerHTML = html;
        }
      }
    }

    function debounce(fn, d) {
      let t;
      return () => {
        clearTimeout(t);
        t = setTimeout(fn, d);
      };
    }

    if (searchInput) searchInput.addEventListener("input", debounce(() => { page = 1; render(); }, 160));
    filters.forEach((f) => f.addEventListener("change", () => { page = 1; render(); }));
    if (pager)
      pager.addEventListener("click", (e) => {
        const b = e.target.closest("button[data-go]");
        if (!b) return;
        const g = b.dataset.go;
        const pages = Math.max(1, Math.ceil(filtered().length / perPage));
        if (g === "prev") page = Math.max(1, page - 1);
        else if (g === "next") page = Math.min(pages, page + 1);
        else page = parseInt(g, 10);
        render();
        root.scrollIntoView({ behavior: "smooth", block: "start" });
      });

    document.addEventListener("i18n:changed", render);

    render();
  }

  // Capabilities table
  initTable({
    rootId: "capabilities-table",
    src: "assets/data/capabilities.json",
    perPage: 12,
    unit: "capability",
    unitPlural: "capabilities",
    unitKey: "tbl.cap.one",
    unitKeyPlural: "tbl.cap.many",
    searchKeys: ["pn", "designation", "oem", "ata"],
    rowTpl: (r) => `
      <tr>
        <td><span class="pn">${r.pn}</span></td>
        <td>${r.designation}</td>
        <td>${r.oem}</td>
        <td><span class="badge badge--outline">${r.ata}</span></td>
        <td>${r.ratingEasa}</td>
        <td>${r.workEasa}</td>
        <td>${r.ratingFaa}</td>
      </tr>`,
  });

  // Inventory table
  initTable({
    rootId: "inventory-table",
    src: "assets/data/inventory.json",
    perPage: 12,
    unit: "reference",
    unitPlural: "references",
    unitKey: "tbl.ref.one",
    unitKeyPlural: "tbl.ref.many",
    searchKeys: ["pn", "designation"],
    rowTpl: (r) => `
      <tr>
        <td><span class="pn">${r.pn}</span></td>
        <td>${r.designation}</td>
        <td>${r.stock}</td>
        <td><span class="badge ${r.condition === "NEW" ? "badge--new" : "badge--oh"}">${r.condition}</span></td>
        <td>${r.trace}</td>
        <td><a class="link-arrow btn--sm" href="contact.html?intent=spare-parts">${T("tbl.reqquote", "Request quote")}</a></td>
      </tr>`,
  });

  /* ---------- Header state on scroll ---------- */
  const header = document.querySelector(".site-header");
  if (header) {
    const hs = () => header.style.background = window.scrollY > 40 ? "rgba(8,15,24,.94)" : "rgba(11,20,32,.82)";
    window.addEventListener("scroll", hs, { passive: true });
    hs();
  }

  /* ---------- Year ---------- */
  document.querySelectorAll("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));
})();
