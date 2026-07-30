/* =========================================================
   ATELIERS BIGATA / FX LAYER  (vanilla, no deps)
   Aerospace HUD, cockpit and mission-control interactions.
   Layered on top of main.js. Reads fx.css hooks.
   Guards: prefers-reduced-motion, coarse pointer, small screen.
   ========================================================= */
(function () {
  "use strict";

  var mq = function (q) { return window.matchMedia(q).matches; };
  var reduced = mq("(prefers-reduced-motion: reduce)");
  var fine = mq("(hover: hover) and (pointer: fine)");
  var small = mq("(max-width: 900px)");
  var heavy = !reduced && !small;                 // canvas / cursor / tilt / rail
  var el = function (tag, cls, html) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    return n;
  };
  var svgNS = "http://www.w3.org/2000/svg";

  /* =======================================================
     1. LOADER  ·  mission boot (session-once, <= 900ms)
     ======================================================= */
  (function loader() {
    if (reduced) return;
    if (sessionStorage.getItem("bigata_booted")) return;
    sessionStorage.setItem("bigata_booted", "1");

    var wrap = el("div", "");
    wrap.id = "mission-loader";
    wrap.setAttribute("aria-hidden", "true");
    wrap.appendChild(el("div", "loader-core",
      '<img src="assets/img/logo-brand-light.png" alt="" width="150" height="81" style="height:48px;width:auto">' +
      '<div class="loader-bar"></div>' +
      '<div class="loader-txt">Initialisation de l\'interface <b>MRO certifiée</b></div>'
    ));
    document.body.appendChild(wrap);
    document.body.style.overflow = "hidden";

    var release = function () {
      wrap.classList.add("done");
      document.body.style.overflow = "";
      setTimeout(function () { if (wrap.parentNode) wrap.parentNode.removeChild(wrap); }, 600);
    };
    // <= 900ms, or as soon as the page is ready, whichever is sooner-ish
    var t = setTimeout(release, 900);
    window.addEventListener("load", function () {
      clearTimeout(t);
      setTimeout(release, 350);
    });
  })();

  /* =======================================================
     2. CURSOR HALO  (desktop, fine pointer)
     ======================================================= */
  (function cursor() {
    if (!heavy || !fine) return;
    var dot = el("div", "hud-cursor");
    document.body.appendChild(dot);
    var x = 0, y = 0, cx = 0, cy = 0, on = false, raf = 0;
    var tick = function () {
      cx += (x - cx) * 0.22;
      cy += (y - cy) * 0.22;
      dot.style.transform = "translate(" + cx + "px," + cy + "px)";
      raf = requestAnimationFrame(tick);
    };
    window.addEventListener("mousemove", function (e) {
      x = e.clientX; y = e.clientY;
      if (!on) { on = true; document.body.classList.add("cursor-on"); tick(); }
      var t = e.target;
      var hot = t.closest && t.closest("a,button,.card,.svc,.cert-card,.mc-card,input,select,[data-tilt]");
      dot.classList.toggle("active", !!hot);
    }, { passive: true });
    window.addEventListener("mouseout", function (e) {
      if (!e.relatedTarget) { document.body.classList.remove("cursor-on"); }
    });
  })();

  /* =======================================================
     3. MISSION RAIL  ·  scroll = climb to flight level
     ======================================================= */
  (function missionRail() {
    if (!heavy) return;
    var rail = el("div", "mission-rail");
    rail.setAttribute("aria-hidden", "true");
    var ticks = "";
    for (var i = 0; i <= 8; i++) ticks += '<i class="rail-tick" style="top:' + (i * 12.5) + '%"></i>';
    rail.innerHTML =
      '<span class="rail-line"></span>' + ticks +
      '<span class="rail-node"><i class="rail-alt">FL010</i></span>';
    document.body.appendChild(rail);
    var node = rail.querySelector(".rail-node");
    var alt = rail.querySelector(".rail-alt");
    var ticking = false;
    var update = function () {
      ticking = false;
      var h = document.documentElement;
      var max = h.scrollHeight - h.clientHeight;
      var p = max > 0 ? Math.min(h.scrollTop / max, 1) : 0;
      node.style.top = (p * 100) + "%";
      var fl = Math.round((10 + p * 400) / 5) * 5;      // FL010 -> FL410
      alt.textContent = "FL" + String(fl).padStart(3, "0");
    };
    window.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; requestAnimationFrame(update); }
    }, { passive: true });
    update();
  })();

  /* =======================================================
     5. HERO  ·  orbital grid canvas + HUD + radar + trajectory
     ======================================================= */
  var hero = document.querySelector(".hero");
  if (hero) {
    hero.style.position = hero.style.position || "relative";

    // 5a. HUD frame + readouts (CSS-animated on load)
    if (!small) {
      var hud = el("div", "hero-hud");
      hud.setAttribute("aria-hidden", "true");
      hud.innerHTML =
        '<span class="hud-corner tl"></span><span class="hud-corner tr"></span>' +
        '<span class="hud-corner bl"></span><span class="hud-corner br"></span>' +
        '<div class="hud-readout hud-tl">' +
          '<span>BASE <b class="hi">EYSINES · FR</b></span>' +
          '<span>N 44.8878&deg;</span><span>W 00.6478&deg;</span>' +
        '</div>' +
        '<div class="hud-readout hud-br">' +
          '<span>SCOPE <b class="hi">ATA 25 / 26 / 35</b></span>' +
          '<span>STATUS <b class="hi">OPERATIONAL</b></span>' +
          '<span>SINCE 1942</span>' +
        '</div>';
      hero.appendChild(hud);

      // trajectory line crossing the hero
      var traj = document.createElementNS(svgNS, "svg");
      traj.setAttribute("class", "hud-trajectory");
      traj.setAttribute("viewBox", "0 0 1000 600");
      traj.setAttribute("preserveAspectRatio", "none");
      traj.setAttribute("aria-hidden", "true");
      traj.innerHTML =
        '<path class="traj-path" d="M-20 470 C 260 430, 420 250, 1020 120"></path>' +
        '<circle class="traj-dot" r="3.4"></circle>';
      hero.appendChild(traj);
      // ride the dot along the path once, then park it
      var tp = traj.querySelector(".traj-path");
      var td = traj.querySelector(".traj-dot");
      if (tp.getTotalLength && !reduced) {
        var L = tp.getTotalLength(), t0 = 0, dur = 2600;
        var ride = function (now) {
          if (!t0) t0 = now;
          var p = Math.min((now - t0) / dur, 1);
          var pt = tp.getPointAtLength(p * L);
          td.setAttribute("cx", pt.x); td.setAttribute("cy", pt.y);
          if (p < 1) requestAnimationFrame(ride);
        };
        requestAnimationFrame(ride);
      }

      // radar sweep over the existing roundel
      var radar = el("div", "hero-radar", '<span class="sweep"></span>');
      radar.setAttribute("aria-hidden", "true");
      hero.appendChild(radar);
    }

    // 5b. orbital grid + drifting particles canvas w/ mouse parallax
    if (heavy) {
      var cv = el("canvas", "hero-fx");
      cv.setAttribute("aria-hidden", "true");
      hero.insertBefore(cv, hero.firstChild);
      var ctx = cv.getContext("2d");
      var W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 2);
      var pts = [], NP = 58, mx = 0, my = 0, tmx = 0, tmy = 0, cxr = 0, cyr = 0;

      var resize = function () {
        var r = hero.getBoundingClientRect();
        W = r.width; H = r.height; cxr = W * 0.72; cyr = H * 0.5;
        cv.width = W * dpr; cv.height = H * dpr;
        cv.style.width = W + "px"; cv.style.height = H + "px";
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      };
      var seed = function () {
        pts = [];
        for (var i = 0; i < NP; i++) {
          pts.push({
            x: Math.random(), y: Math.random(),
            z: 0.3 + Math.random() * 0.7,
            vx: (Math.random() - 0.5) * 0.00018,
            vy: (Math.random() - 0.5) * 0.00018,
            r: 0.6 + Math.random() * 1.4
          });
        }
      };
      var draw = function () {
        if (document.hidden) { raf2 = requestAnimationFrame(draw); return; }
        mx += (tmx - mx) * 0.06; my += (tmy - my) * 0.06;
        ctx.clearRect(0, 0, W, H);

        // concentric orbital rings around the roundel focus
        var ox = cxr + mx * 26, oy = cyr + my * 22;
        ctx.lineWidth = 1;
        for (var k = 1; k <= 4; k++) {
          ctx.beginPath();
          ctx.arc(ox, oy, 60 * k + 20, 0, Math.PI * 2);
          ctx.strokeStyle = "rgba(70,198,224," + (0.05 - k * 0.007).toFixed(3) + ")";
          ctx.stroke();
        }
        // particles + parallax by depth
        for (var i = 0; i < pts.length; i++) {
          var p = pts[i];
          p.x += p.vx; p.y += p.vy;
          if (p.x < 0) p.x += 1; if (p.x > 1) p.x -= 1;
          if (p.y < 0) p.y += 1; if (p.y > 1) p.y -= 1;
          var px = p.x * W + mx * 18 * p.z;
          var py = p.y * H + my * 16 * p.z;
          ctx.beginPath();
          ctx.arc(px, py, p.r * p.z, 0, Math.PI * 2);
          ctx.fillStyle = "rgba(120,160,190," + (0.10 + p.z * 0.16).toFixed(3) + ")";
          ctx.fill();
        }
        raf2 = requestAnimationFrame(draw);
      };
      var raf2 = 0;
      resize(); seed(); draw();
      window.addEventListener("resize", resize, { passive: true });
      hero.addEventListener("mousemove", function (e) {
        var r = hero.getBoundingClientRect();
        tmx = ((e.clientX - r.left) / r.width - 0.5) * 2;
        tmy = ((e.clientY - r.top) / r.height - 0.5) * 2;
      }, { passive: true });
      hero.addEventListener("mouseleave", function () { tmx = 0; tmy = 0; }, { passive: true });
    }
  }

  /* =======================================================
     6. COUNTERS  ·  add blinking caret while counting
     ======================================================= */
  (function counterCaret() {
    if (reduced) return;
    var nums = document.querySelectorAll(".proof .num[data-count]");
    if (!nums.length) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        var n = e.target;
        n.classList.add("counting");
        setTimeout(function () { n.classList.remove("counting"); }, 1550);
        io.unobserve(n);
      });
    }, { threshold: 0.5 });
    nums.forEach(function (n) { io.observe(n); });
  })();

  /* =======================================================
     7. HUD CARDS  ·  tilt, scan sweep, micro data label
     ======================================================= */
  (function hudCards() {
    var svc = [].slice.call(document.querySelectorAll(".svc.card--dark"));
    var certs = [].slice.call(document.querySelectorAll(".cert-card"));
    var logis = [].slice.call(document.querySelectorAll(".logi-cell"));
    var eqs = [].slice.call(document.querySelectorAll(".eq-card"));

    var addScan = function (node) {
      if (node.querySelector(".hud-scan")) return;
      node.appendChild(el("span", "hud-scan"));
    };
    var addMeta = function (node, txt) {
      if (node.querySelector(".hud-meta")) return;
      var m = el("span", "hud-meta", txt);
      m.setAttribute("aria-hidden", "true");
      node.appendChild(m);
    };
    var pad = function (i) { return String(i + 1).padStart(2, "0"); };

    svc.forEach(function (n, i) { addScan(n); addMeta(n, "SYS&middot;" + pad(i)); });
    logis.forEach(function (n, i) { addScan(n); addMeta(n, "OPS&middot;" + pad(i)); });
    eqs.forEach(function (n) { addScan(n); });

    // certifications: check mark + status + scan
    certs.forEach(function (n) {
      addScan(n);
      addMeta(n, "AUTH");
      if (!n.querySelector(".cert-check")) {
        var chk = document.createElementNS(svgNS, "svg");
        chk.setAttribute("class", "cert-check");
        chk.setAttribute("viewBox", "0 0 24 24");
        chk.setAttribute("aria-hidden", "true");
        chk.innerHTML = '<circle cx="12" cy="12" r="10"></circle><path d="M7 12.5l3.2 3.2L17 8.5"></path>';
        n.appendChild(chk);
      }
      var badge = n.querySelector(".cert-badge");
      if (badge && !n.querySelector(".cert-status")) {
        var st = el("span", "cert-status", "System validated");
        badge.insertAdjacentElement("afterend", st);
      }
    });

    // 3D tilt (desktop only)
    if (heavy && fine) {
      var tiltables = svc.concat(certs, eqs, [].slice.call(document.querySelectorAll(".mc-card")));
      tiltables.forEach(function (n) {
        n.setAttribute("data-tilt", "");
        n.addEventListener("mousemove", function (e) {
          var r = n.getBoundingClientRect();
          var dx = (e.clientX - r.left) / r.width - 0.5;
          var dy = (e.clientY - r.top) / r.height - 0.5;
          n.style.transform =
            "perspective(760px) rotateX(" + (-dy * 5).toFixed(2) + "deg) rotateY(" +
            (dx * 6).toFixed(2) + "deg) translateY(-3px)";
        });
        n.addEventListener("mouseleave", function () { n.style.transform = ""; });
      });
    }
  })();

  /* =======================================================
     8. CAPABILITIES  ·  radar console backdrop
     ======================================================= */
  (function capRadar() {
    var cap = document.getElementById("cap-preview");
    if (!cap || small) return;
    if (cap.querySelector(".radar-bg")) return;
    var svg = document.createElementNS(svgNS, "svg");
    svg.setAttribute("class", "radar-bg");
    svg.setAttribute("viewBox", "0 0 260 260");
    svg.setAttribute("aria-hidden", "true");
    svg.innerHTML =
      '<circle class="ring" cx="130" cy="130" r="120"></circle>' +
      '<circle class="ring" cx="130" cy="130" r="86"></circle>' +
      '<circle class="ring" cx="130" cy="130" r="52"></circle>' +
      '<line class="ring" x1="10" y1="130" x2="250" y2="130"></line>' +
      '<line class="ring" x1="130" y1="10" x2="130" y2="250"></line>' +
      '<g class="sweep2"><path d="M130 130 L130 10 A120 120 0 0 1 236 74 Z" ' +
      'fill="url(#capg)"></path></g>' +
      '<defs><radialGradient id="capg" cx="50%" cy="50%" r="50%">' +
      '<stop offset="0%" stop-color="rgba(70,198,224,.22)"></stop>' +
      '<stop offset="100%" stop-color="rgba(70,198,224,0)"></stop>' +
      '</radialGradient></defs>';
    cap.insertBefore(svg, cap.firstChild);
  })();

  /* =======================================================
     9. LOGISTICS  ·  animate the route-map plane along its arc
     ======================================================= */
  (function routePlane() {
    var main = document.querySelector(".route-map #rm-main");
    var plane = document.querySelector(".route-map .rm-plane");
    var ping = document.querySelector(".route-map .rm-ping");
    if (!main || !plane || !main.getTotalLength) return;
    var L = main.getTotalLength();
    if (reduced) {
      var end = main.getPointAtLength(L);
      plane.setAttribute("transform", "translate(" + end.x + "," + end.y + ")");
      return;
    }
    var dur = 5200, t0 = 0;
    var step = function (now) {
      if (document.hidden) { requestAnimationFrame(step); return; }
      if (!t0) t0 = now;
      var raw = ((now - t0) % dur) / dur;
      var pt = main.getPointAtLength(raw * L);
      var nx = main.getPointAtLength(Math.min(raw + 0.01, 1) * L);
      var ang = Math.atan2(nx.y - pt.y, nx.x - pt.x) * 180 / Math.PI;
      plane.setAttribute("transform",
        "translate(" + pt.x.toFixed(2) + "," + pt.y.toFixed(2) + ") rotate(" + ang.toFixed(1) + ")");
      if (ping) {
        var pp = (raw < 0.5) ? 0 : (raw - 0.5) * 2;
        ping.setAttribute("r", (2 + pp * 8).toFixed(2));
        ping.setAttribute("opacity", (0.6 * (1 - pp)).toFixed(2));
      }
      requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  })();

})();
