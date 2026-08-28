(() => {
  const css = `
[data-reveal]{opacity:1!important;transform:none!important;transition:none!important}
.solution-collage .pin-drag img{opacity:1!important;transform:none!important;transition:none!important}
.theme-grid img,.fb-mosaic .fb-card{opacity:1!important;transform:none!important;transition:none!important}
.hero-float{opacity:1!important;transform:none!important;animation:none!important}
.blur-card{opacity:1!important;transform:translateY(var(--ty,0))!important;animation:none!important}
.hero-heading .wipe{animation:none!important}
.hero-orb{animation:none!important}
.btn-shine::before{animation:none!important;display:none!important}
.beam-h::after,.beam-v::after{animation:none!important;display:none!important}
.dial-spin,.dial-spin .icon{animation:none!important}
.to-top{display:none!important}
html{scroll-behavior:auto!important}
`;
  document.getElementById('__diffcss')?.remove();
  const st = document.createElement('style');
  st.id = '__diffcss';
  st.textContent = css;
  document.head.appendChild(st);
  const secs = [...document.querySelectorAll('main > section')];
  const top = e => Math.round(e.getBoundingClientRect().top + scrollY);
  const f = document.querySelector('footer');
  const vh = innerHeight;
  window.__frames = [
    ['hdr-hero', 0],
    ['hero-bot', top(secs[0]) + secs[0].offsetHeight - vh],
    ['solutions-top', top(secs[1])],
    ['solutions-bot', top(secs[1]) + secs[1].offsetHeight - vh],
    ['benefits-top', top(secs[2])],
    ['benefits-bot', top(secs[2]) + secs[2].offsetHeight - vh],
    ['grow', top(secs[3])],
    ['security', top(secs[4])],
    ['integration', top(secs[5])],
    ['ecosystem', top(secs[6])],
    ['themes', top(secs[7])],
    ['feedback-top', top(secs[8])],
    ['feedback-bot', top(secs[8]) + secs[8].offsetHeight - vh],
    ['footer-top', top(f)],
    ['footer-bot', top(f) + f.offsetHeight - vh],
  ];
  window.__go = i => {
    window.scrollTo(0, window.__frames[i][1]);
    // the header state listener is async; fire it now so the screenshot
    // never catches the previous state
    window.dispatchEvent(new Event('scroll'));
    return window.__frames[i][0] + '@' + window.__frames[i][1];
  };
  return JSON.stringify({ vw: innerWidth, vh: vh, secs: secs.map(s => s.offsetHeight).join(','), frames: window.__frames.map(x => x[0] + ':' + x[1]).join(' ') });
})()
