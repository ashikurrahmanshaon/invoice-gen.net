/* invoice-gen.net — motion: header, scroll reveals, accordions, hero product demo, phone action bar.
   Everything here is an enhancement: the page reads fine if this file never runs. */
(function () {
  "use strict";
  const reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));

  function header() {
    const h = $(".site-header");
    if (!h) return;
    let ticking = false;
    const set = () => { h.classList.toggle("scrolled", window.scrollY > 8); ticking = false; };
    window.addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(set); } }, { passive: true });
    set();
    $$(".nav a").forEach((a) => a.addEventListener("click", () => {
      const nav = $(".nav"), t = $(".nav-toggle");
      if (nav && nav.classList.contains("open")) { nav.classList.remove("open"); if (t) t.setAttribute("aria-expanded", "false"); }
    }));
    // Tools menu: opens on click (and hover on desktop), closes on outside click or Escape
    const drop = $(".nav-drop"), btn = $(".nav-drop-btn");
    if (drop && btn) {
      const setOpen = (o) => { drop.classList.toggle("open", o); btn.setAttribute("aria-expanded", String(o)); };
      btn.addEventListener("click", (e) => { e.stopPropagation(); setOpen(!drop.classList.contains("open")); });
      document.addEventListener("click", (e) => { if (!drop.contains(e.target)) setOpen(false); });
      document.addEventListener("keydown", (e) => { if (e.key === "Escape") setOpen(false); });
      const fine = window.matchMedia("(hover: hover) and (min-width: 861px)");
      drop.addEventListener("mouseenter", () => { if (fine.matches) setOpen(true); });
      drop.addEventListener("mouseleave", () => { if (fine.matches) setOpen(false); });
    }
  }

  /* Blocks further down the page rise into place the first time they scroll into view.
     Only blocks that start below the screen are touched, so nothing visible ever blinks,
     and without this script (or with reduced motion) the page simply shows everything. */
  function reveals() {
    if (reduce || !("IntersectionObserver" in window)) return;
    // phones: lists are simply there (rows fading in one by one inside a card read as slow); only the set pieces move,
    // and they start as they enter the screen, so nothing is still faint when the eye reaches it
    const phone = window.matchMedia("(max-width: 700px)").matches;
    const els = $$(phone ? ".how > li, .bill, .ledger, .foot-cta" : ".how > li, .bill, .ledger, .faq > .qa, .guides > li, .tool-grid > li, .blog-grid > li, .foot-cta, .foot-trust > li");
    if (!els.length) return;
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); } });
    }, phone ? { rootMargin: "0px 0px 4% 0px", threshold: 0 } : { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    // measure first, change afterwards: mixing the two would make the browser lay the page out again for every block
    const vh = window.innerHeight;
    const below = els.filter((e) => e.getBoundingClientRect().top >= vh); // blocks already on screen are left alone
    below.forEach((e) => {
      const sibs = e.parentElement ? Array.from(e.parentElement.children) : [];
      e.style.setProperty("--rv", Math.min(Math.max(sibs.indexOf(e), 0), 5));
      if (e.classList.contains("bill")) $$("tbody tr", e).forEach((tr, i) => tr.style.setProperty("--i", i));
      e.classList.add("rv");
      io.observe(e);
    });
    // never leave anything hidden: if a block was not seen in a minute, show it anyway
    setTimeout(() => els.forEach((e) => e.classList.add("is-in")), 60000);
  }

  function accordions() {
    $$("details.qa").forEach((d) => {
      const s = $("summary", d), body = $(".qa-body", d);
      if (!s || !body) return;
      s.addEventListener("click", (e) => {
        if (reduce || !body.animate) return;
        e.preventDefault();
        if (d.open) {
          const a = body.animate([{ height: body.offsetHeight + "px", opacity: 1 }, { height: "0px", opacity: 0 }], { duration: 260, easing: "cubic-bezier(.2,.75,.2,1)" });
          a.onfinish = () => { d.open = false; };
        } else {
          d.open = true;
          body.animate([{ height: "0px", opacity: 0 }, { height: body.offsetHeight + "px", opacity: 1 }], { duration: 340, easing: "cubic-bezier(.2,.75,.2,1)" });
        }
      });
    });
  }

  /* hero: the product mock fills itself in, then the PDF is "downloaded" and sent */
  function heroDemo() {
    const mock = $("#heroMock");
    if (!mock || reduce) { if (mock) mock.classList.add("played"); return; }
    const ins = $$("[data-mtype]", mock);
    const rows = $$("[data-mrow]", mock);
    const total = $("#mockTotal");
    const btn = $("#mockBtn");
    const fmt = (n) => "$" + n.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    ins.forEach((el) => (el.textContent = ""));
    rows.forEach((r) => r.classList.add("pending"));
    total.textContent = fmt(0);
    mock.classList.add("playing");

    async function type(el, text) {
      el.classList.add("typing");
      for (let i = 1; i <= text.length; i++) { el.textContent = text.slice(0, i); await wait(28 + Math.random() * 30); }
      el.classList.remove("typing");
    }
    function count(from, to, ms) {
      return new Promise((done) => {
        const t0 = performance.now();
        const step = (t) => {
          const p = Math.min(1, (t - t0) / ms), e = 1 - Math.pow(1 - p, 3);
          total.textContent = fmt(from + (to - from) * e);
          if (p < 1) requestAnimationFrame(step); else done();
        };
        requestAnimationFrame(step);
      });
    }
    async function play() {
      await wait(700);
      let sum = 0;
      for (let r = 0; r < rows.length; r++) {
        await type(ins[r * 2], ins[r * 2].dataset.mtype);
        await type(ins[r * 2 + 1], ins[r * 2 + 1].dataset.mtype);
        rows[r].classList.remove("pending");
        const v = Number(ins[r * 2 + 1].dataset.mtype);
        await count(sum, sum + v, 420);
        sum += v;
        await wait(150);
      }
      await wait(400);
      btn.classList.add("press");
      await wait(420);
      btn.classList.remove("press");
      mock.classList.add("sent");
      await wait(1400);
      mock.classList.add("paid");
    }
    if ("IntersectionObserver" in window) {
      const io = new IntersectionObserver((en) => { if (en[0].isIntersecting) { io.disconnect(); play(); } }, { threshold: 0.3 });
      io.observe(mock);
    } else play();
  }

  function mobileBar() {
    const bar = $(".mobile-bar"), area = $("#create");
    if (!bar || !area) return;
    if (!("IntersectionObserver" in window)) return bar.classList.add("show");
    // the bar stays only while part of the editor shows between the header and the bar itself
    new IntersectionObserver((en) => bar.classList.toggle("show", en[0].isIntersecting), { rootMargin: "-84px 0px -110px 0px", threshold: 0 }).observe(area);
  }

  /* the scroll effects are set up once the page is idle, so they never slow down the first paint */
  const idle = (f) => (window.requestIdleCallback ? window.requestIdleCallback(f, { timeout: 1500 }) : setTimeout(f, 300));
  function start() { header(); accordions(); heroDemo(); mobileBar(); idle(reveals); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
