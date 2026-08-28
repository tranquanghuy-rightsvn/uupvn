(() => {
  const css = `
html{scroll-behavior:auto!important}
[data-reveal],[data-reveal-children]>*{opacity:1!important;animation:none!important}
.blur-card{opacity:1!important;transform:translateY(var(--ty,0))!important;animation:none!important}
.hero-heading .wipe{animation:none!important}
.hero-chip{animation:none!important}
.logo-track{animation:none!important}
.btn-shine::before{animation:none!important;display:none!important}
.to-top{display:none!important}
`;
  document.getElementById('__rv')?.remove();
  const st = document.createElement('style');
  st.id = '__rv'; st.textContent = css;
  document.head.appendChild(st);

  document.querySelectorAll('[data-reveal],[data-reveal-children]').forEach(e=>e.classList.add('is-visible'));
  const secs = [...document.querySelectorAll('main > section')];
  const top = e => Math.round(e.getBoundingClientRect().top + scrollY);
  const f = document.querySelector('footer');

  window.__at = (n, off) => {
    const el = n === 'footer' ? f : secs[n];
    window.scrollTo(0, top(el) + (off || 0));
    window.dispatchEvent(new Event('scroll'));
    return (n === 'footer' ? 'footer' : n + ':' + (el.id || '-')) + ' h=' + el.offsetHeight + ' y=' + Math.round(scrollY);
  };
  return JSON.stringify({
    vw: innerWidth, vh: innerHeight, docH: document.body.scrollHeight,
    hScroll: document.documentElement.scrollWidth > document.documentElement.clientWidth + 1,
    sections: secs.map((s, i) => i + ':' + (s.id || '-') + ':' + s.offsetHeight).join(' '),
    footer: f.offsetHeight
  });
})()
