/* Webcake clone — shared behaviour: header state, drawer, reveal, lazy video */
(function () {
  'use strict';

  /* ---------- Header turns solid once the page scrolls ---------- */
  var header = document.getElementById('site-header');
  var toTop = document.getElementById('to-top');

  function onScroll() {
    var y = window.scrollY || document.documentElement.scrollTop;
    if (header) header.classList.toggle('is-scrolled', y > 0);
    if (toTop) toTop.classList.toggle('is-visible', y > 400);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  if (toTop) {
    toTop.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  /* ---------- Mobile drawer ---------- */
  var burger = document.getElementById('burger');
  var drawer = document.getElementById('drawer');
  var backdrop = document.getElementById('drawer-backdrop');
  var closeBtn = document.getElementById('drawer-close');

  function setDrawer(open) {
    if (!drawer || !backdrop) return;
    if (open) backdrop.hidden = false;
    drawer.classList.toggle('is-open', open);
    backdrop.classList.toggle('is-open', open);
    document.body.style.overflow = open ? 'hidden' : '';
    if (burger) burger.setAttribute('aria-expanded', String(open));
    if (!open) {
      // keep it out of the tab order once the transition has finished
      window.setTimeout(function () {
        if (!drawer.classList.contains('is-open')) backdrop.hidden = true;
      }, 320);
    }
  }

  if (burger) burger.addEventListener('click', function () { setDrawer(true); });
  if (closeBtn) closeBtn.addEventListener('click', function () { setDrawer(false); });
  if (backdrop) backdrop.addEventListener('click', function () { setDrawer(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') setDrawer(false);
  });
  if (drawer) {
    drawer.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { setDrawer(false); });
    });
  }

  /* ---------- Scroll reveal ----------
     [data-reveal]      slides the block up into place
     [data-reveal-grid] hands the .is-visible flag to the grid so its children
                        can each animate from their own direction              */
  var revealTargets = document.querySelectorAll('[data-reveal], [data-reveal-grid]');

  if (!('IntersectionObserver' in window)) {
    revealTargets.forEach(function (el) { el.classList.add('is-visible'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('is-visible');
        io.unobserve(entry.target);
      });
    }, { rootMargin: '0px 0px -12% 0px', threshold: 0.08 });
    revealTargets.forEach(function (el) { io.observe(el); });
  }

  /* ---------- Videos load only when they come into view ---------- */
  var videos = document.querySelectorAll('video[data-src]');

  function loadVideo(v) {
    if (v.src) return;
    v.src = v.getAttribute('data-src');
    v.muted = true;
    var p = v.play();
    if (p && typeof p.catch === 'function') p.catch(function () { /* autoplay blocked */ });
  }

  if (!('IntersectionObserver' in window)) {
    videos.forEach(loadVideo);
  } else {
    var vio = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        loadVideo(entry.target);
        vio.unobserve(entry.target);
      });
    }, { rootMargin: '200px 0px' });
    videos.forEach(function (v) { vio.observe(v); });
  }
})();
