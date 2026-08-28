/* Webcake clone — testimonial carousel (only active below the lg breakpoint).
   One card per slide; the viewport shows one card on phones and two from the
   md breakpoint up, so the number of pages changes with the layout. */
(function () {
  'use strict';

  var root = document.getElementById('fb-carousel');
  var track = document.getElementById('fb-track');
  var dotsBox = document.getElementById('fb-dots');
  if (!root || !track || !dotsBox) return;

  var slides = track.children;
  var total = slides.length;
  if (total < 2) return;

  var DELAY = 6000;
  var mqTwoUp = window.matchMedia('(min-width: 768px)');
  var mqDesktop = window.matchMedia('(min-width: 1024px)');
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  var page = 0;
  var timer = null;

  function perView() { return mqTwoUp.matches ? 2 : 1; }
  function pageCount() { return Math.ceil(total / perView()); }

  function render() {
    var per = perView();
    var pages = pageCount();
    if (page > pages - 1) page = pages - 1;

    track.style.transform = 'translateX(' + (-page * 100) + '%)';

    // rebuild the dots only when the page count actually changed
    if (dotsBox.children.length !== pages) {
      dotsBox.textContent = '';
      for (var i = 0; i < pages; i++) {
        var b = document.createElement('button');
        b.type = 'button';
        b.setAttribute('aria-label', 'Nhóm phản hồi ' + (i + 1));
        b.addEventListener('click', (function (n) {
          return function () { page = n; render(); restart(); };
        })(i));
        dotsBox.appendChild(b);
      }
    }
    for (var j = 0; j < dotsBox.children.length; j++) {
      dotsBox.children[j].setAttribute('aria-current', j === page ? 'true' : 'false');
    }

    // slides outside the current page should not be reachable by keyboard
    for (var k = 0; k < total; k++) {
      var visible = k >= page * per && k < (page + 1) * per;
      slides[k].setAttribute('aria-hidden', visible ? 'false' : 'true');
    }
  }

  function go(delta) {
    var pages = pageCount();
    page = (page + delta + pages) % pages;
    render();
  }

  function start() {
    if (timer || mqDesktop.matches || reduceMotion.matches) return;
    timer = window.setInterval(function () { go(1); }, DELAY);
  }
  function stop() {
    if (!timer) return;
    window.clearInterval(timer);
    timer = null;
  }
  function restart() { stop(); start(); }

  root.addEventListener('mouseenter', stop);
  root.addEventListener('mouseleave', start);

  var x0 = null;
  root.addEventListener('touchstart', function (e) {
    x0 = e.touches[0].clientX;
    stop();
  }, { passive: true });
  root.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 40) go(dx < 0 ? 1 : -1);
    x0 = null;
    start();
  }, { passive: true });

  function sync() { render(); if (mqDesktop.matches) stop(); else start(); }

  [mqTwoUp, mqDesktop].forEach(function (mq) {
    if (mq.addEventListener) mq.addEventListener('change', sync);
    else mq.addListener(sync);
  });

  sync();
})();
