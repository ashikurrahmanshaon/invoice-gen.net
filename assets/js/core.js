/* invoice-gen.net — shared helpers: Supabase client, session, toasts, header */
(function () {
  "use strict";
  const cfg = window.IG_CONFIG || {};
  const IG = (window.IG = window.IG || {});

  // Accounts are loaded only when needed, so first visits stay light and fast.
  // served from this site, not a CDN: one connection, cached for a month
  const SUPABASE_JS = "/assets/vendor/supabase.js?v=2.45.4";
  IG.cfgReady = !!(cfg.SUPABASE_URL && cfg.SUPABASE_ANON_KEY);
  IG.cloudReady = false;
  IG.cloud = null;
  /* Analytics events (Google tag through Tag Manager); does nothing if blocked or declined */
  IG.track = function (name, params) {
    /* send_to is needed: the Google tag is loaded by Tag Manager and only picks up events addressed to it */
    try { if (typeof window.gtag === "function") window.gtag("event", name, Object.assign({ send_to: "G-H0N8B0ZCWV" }, params || {})); } catch (e) { /* ignore */ }
  };
  IG.hasSession = function () { return document.documentElement.classList.contains("has-session"); };
  IG.loadCloud = function () {
    if (IG._cloudP) return IG._cloudP;
    IG._cloudP = new Promise((resolve) => {
      if (!IG.cfgReady) return resolve(null);
      const make = () => {
        try {
          IG.cloud = window.supabase.createClient(cfg.SUPABASE_URL, cfg.SUPABASE_ANON_KEY, {
            auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true }
          });
          IG.cloudReady = true;
        } catch (e) { IG.cloud = null; }
        resolve(IG.cloud);
      };
      if (window.supabase && window.supabase.createClient) return make();
      const s = document.createElement("script");
      s.src = SUPABASE_JS; s.async = true;
      s.onload = make; s.onerror = () => resolve(null);
      document.head.appendChild(s);
    });
    return IG._cloudP;
  };

  /* drafts live for this tab only (cleared when the tab is closed) */
  IG.draft = {
    get() { try { const v = sessionStorage.getItem("ig_draft"); return v ? JSON.parse(v) : null; } catch (e) { return null; } },
    set(v) { try { sessionStorage.setItem("ig_draft", JSON.stringify(v)); } catch (e) { /* ignore */ } },
    remove() { try { sessionStorage.removeItem("ig_draft"); } catch (e) { /* ignore */ } }
  };
  try { localStorage.removeItem("ig_draft"); } catch (e) { /* old permanent drafts */ }

  IG.getUser = async function () {
    if (!IG.cloud) {
      if (!IG.hasSession()) return null;
      await IG.loadCloud();
      if (!IG.cloud) return null;
    }
    try {
      const { data } = await IG.cloud.auth.getSession();
      return (data && data.session && data.session.user) || null;
    } catch (e) {
      return null;
    }
  };

  IG.signOut = async function () {
    if (IG.cloud) await IG.cloud.auth.signOut();
    window.location.href = "/";
  };

  /* small safe storage wrapper */
  IG.store = {
    get(key, fallback) {
      try {
        const v = window.localStorage.getItem(key);
        return v === null ? fallback : JSON.parse(v);
      } catch (e) {
        return fallback;
      }
    },
    set(key, value) {
      try {
        window.localStorage.setItem(key, JSON.stringify(value));
      } catch (e) { /* storage full or blocked: ignore */ }
    },
    remove(key) {
      try { window.localStorage.removeItem(key); } catch (e) { /* ignore */ }
    }
  };

  IG.esc = function (s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  };

  IG.toast = function (msg, kind) {
    let zone = document.querySelector(".toast-zone");
    if (!zone) {
      zone = document.createElement("div");
      zone.className = "toast-zone";
      zone.setAttribute("role", "status");
      zone.setAttribute("aria-live", "polite");
      document.body.appendChild(zone);
    }
    // the same message only once on screen
    if ([].some.call(zone.children, (t) => t.textContent === msg)) return;
    const t = document.createElement("div");
    t.className = "toast" + (kind ? " " + kind : "");
    t.textContent = msg;
    zone.appendChild(t);
    setTimeout(() => t.remove(), kind === "err" ? 6500 : 3800);
  };

  /* header: mobile menu + logged-in state */
  IG.initHeader = async function () {
    const toggle = document.querySelector(".nav-toggle");
    const nav = document.querySelector(".nav");
    if (toggle && nav) {
      const scrim = document.createElement("div");
      scrim.className = "nav-scrim";
      document.body.appendChild(scrim);
      const set = (open) => {
        nav.classList.toggle("open", open);
        toggle.setAttribute("aria-expanded", String(open));
        document.documentElement.classList.toggle("nav-open", open);
      };
      toggle.addEventListener("click", () => set(!nav.classList.contains("open")));
      scrim.addEventListener("click", () => set(false));
      document.addEventListener("keydown", (e) => { if (e.key === "Escape" && nav.classList.contains("open")) set(false); });
      nav.addEventListener("click", (e) => { if (e.target.closest("a")) set(false); });
      /* dropdown menus: the arrow opens one (tap on phones, click or keyboard on computers) */
      const mms = nav.querySelectorAll("[data-mm]");
      mms.forEach((mm) => {
        const btn = mm.querySelector(".mm-btn");
        if (!btn) return;
        btn.addEventListener("click", (e) => {
          e.preventDefault(); e.stopPropagation();
          const open = !mm.classList.contains("open");
          mms.forEach((o) => { o.classList.remove("open"); const b = o.querySelector(".mm-btn"); if (b) b.setAttribute("aria-expanded", "false"); });
          mm.classList.toggle("open", open); btn.setAttribute("aria-expanded", String(open));
        });
      });
      document.addEventListener("click", (e) => { if (!e.target.closest("[data-mm]")) mms.forEach((o) => { o.classList.remove("open"); const b = o.querySelector(".mm-btn"); if (b) b.setAttribute("aria-expanded", "false"); }); });
      document.addEventListener("keydown", (e) => { if (e.key === "Escape") mms.forEach((o) => { o.classList.remove("open"); const b = o.querySelector(".mm-btn"); if (b) b.setAttribute("aria-expanded", "false"); }); });
    }
    const user = await IG.getUser();
    document.documentElement.classList.toggle("has-session", !!user);
    document.querySelectorAll('[data-auth="in"]').forEach((el) => (el.hidden = !user));
    document.querySelectorAll('[data-auth="out"]').forEach((el) => (el.hidden = !!user));
    const av = document.getElementById("navAvatar");
    if (av && user && user.email) { av.textContent = user.email.charAt(0).toUpperCase(); av.parentElement.title = user.email; }
    document.querySelectorAll("[data-signout]").forEach((el) =>
      el.addEventListener("click", (e) => {
        e.preventDefault();
        IG.signOut();
      })
    );
    const y = document.querySelector("[data-year]");
    if (y) y.textContent = new Date().getFullYear();
    return user;
  };

  /* database errors in plain words; a missing table means account storage is still being set up */
  IG.dbError = function (e) {
    const m = String((e && (e.message || e.code)) || e || "");
    if (/schema cache|does not exist|PGRST205|42P01/i.test(m)) return "Saving to accounts is being set up and will be ready soon. Your work is kept in this browser; download the PDF to keep a copy.";
    if (/failed to fetch|network|load failed/i.test(m)) return "Can't reach the server. Check your internet connection and try again.";
    if (/JWT|expired|not authenticated|401/i.test(m)) return "Your login has expired. Log in again to keep saving.";
    return m || "Something went wrong. Try again.";
  };

  /* "Copy link" in share bars */
  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-copy]"); if (!b) return;
    const done = () => { const t = b.querySelector("span"); if (!t) return; const o = t.textContent; t.textContent = "Copied"; setTimeout(() => (t.textContent = o), 1600); };
    if (navigator.clipboard) navigator.clipboard.writeText(b.dataset.copy).then(done, () => window.prompt("Copy this link:", b.dataset.copy));
    else window.prompt("Copy this link:", b.dataset.copy);
  });

  /* phones: tapping a number box selects what is in it, so typing replaces the 0 (or the 1) instead of adding to it.
     With a mouse this only happens for a box that holds 0, so a click can still place the cursor inside a number. */
  document.addEventListener("focusin", (e) => {
    const el = e.target;
    if (!el || el.tagName !== "INPUT" || el.readOnly || !el.value) return;
    const im = el.getAttribute("inputmode");
    if (im !== "decimal" && im !== "numeric") return;
    const touch = window.matchMedia && window.matchMedia("(pointer: coarse)").matches;
    if (!touch && parseFloat(el.value) !== 0) return;
    setTimeout(() => { try { if (document.activeElement === el) el.setSelectionRange(0, el.value.length); } catch (_) {} }, 0);
  });


  /* phones show the page's own colour when you pull past an edge: white behind the header at the top,
     the footer's colour behind the footer at the bottom, instead of a white strip under a dark footer */
  (function () {
    const root = document.documentElement; let dark = false, queued = false;
    const check = () => {
      queued = false;
      const foot = document.querySelector(".site-footer"); if (!foot) return;
      const d = window.scrollY > 120 && window.scrollY + window.innerHeight > root.scrollHeight - 320;
      if (d === dark) return;
      dark = d; root.style.backgroundColor = d ? getComputedStyle(foot).backgroundColor : "";
    };
    window.addEventListener("scroll", () => { if (!queued) { queued = true; requestAnimationFrame(check); } }, { passive: true });
  })();

  document.addEventListener("DOMContentLoaded", () => {
    IG.headerReady = IG.initHeader();
  });
})();
