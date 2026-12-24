/* invoice-gen.net — motion: questions that open, and the action bar on phones.
   Everything here is an enhancement: the page reads fine if this file never runs. */
(function () {
  "use strict";
  const reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));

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

  function mobileBar() {
    const bar = $(".mobile-bar"), area = $("#create");
    if (!bar || !area) return;
    if (!("IntersectionObserver" in window)) return bar.classList.add("show");
    // the bar stays only while part of the editor shows between the header and the bar itself
    new IntersectionObserver((en) => bar.classList.toggle("show", en[0].isIntersecting), { rootMargin: "-84px 0px -110px 0px", threshold: 0 }).observe(area);
  }

  function start() { accordions(); mobileBar(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
