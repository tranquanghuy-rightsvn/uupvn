/* Uup.vn — comparison tabs, FAQ accordion, consultation form */
(function () {
  'use strict';

  /* ---------- Comparison tabs ---------- */
  var tablist = document.getElementById('compare-tabs');
  if (tablist) {
    var tabs = [].slice.call(tablist.querySelectorAll('.tab-btn'));

    function select(tab) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', String(on));
        var panel = document.getElementById(t.getAttribute('aria-controls'));
        if (panel) panel.hidden = !on;
      });
    }

    tabs.forEach(function (tab, i) {
      tab.addEventListener('click', function () { select(tab); });
      // left/right arrows move between tabs, as expected of a tablist
      tab.addEventListener('keydown', function (e) {
        var dir = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (!dir) return;
        e.preventDefault();
        var next = tabs[(i + dir + tabs.length) % tabs.length];
        select(next);
        next.focus();
      });
    });
  }

  /* ---------- FAQ accordion ----------
     One panel open at a time; the height transition itself is CSS. */
  var faq = document.getElementById('faq-list');
  if (faq) {
    faq.addEventListener('click', function (e) {
      var btn = e.target.closest('.faq-q');
      if (!btn) return;
      var item = btn.closest('.faq-item');
      var open = item.classList.contains('is-open');

      faq.querySelectorAll('.faq-item.is-open').forEach(function (other) {
        other.classList.remove('is-open');
        other.querySelector('.faq-q').setAttribute('aria-expanded', 'false');
      });

      if (!open) {
        item.classList.add('is-open');
        btn.setAttribute('aria-expanded', 'true');
      }
    });
  }

  /* ---------- Consultation form ----------
     Static site: nothing to post to, so the form validates and confirms
     locally rather than pretending to send. */
  var form = document.getElementById('consult-form');
  var status = document.getElementById('form-status');
  if (form && status) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();

      var invalid = null;
      [].slice.call(form.querySelectorAll('input[required]')).forEach(function (f) {
        if (!f.checkValidity() && !invalid) invalid = f;
      });
      var phone = form.querySelector('#f-phone');
      if (!invalid && phone && !phone.checkValidity()) invalid = phone;

      if (invalid) {
        status.hidden = false;
        status.style.background = 'rgba(194, 91, 91, .1)';
        status.style.color = '#a94848';
        status.textContent = 'Vui lòng kiểm tra lại các trường bắt buộc (họ tên, trung tâm, số điện thoại).';
        invalid.focus();
        return;
      }

      var name = form.querySelector('#f-name').value.trim();
      status.hidden = false;
      status.style.background = '';
      status.style.color = '';
      status.textContent = 'Cảm ơn ' + name + '! Uup đã nhận thông tin và sẽ liên hệ trong vòng 24 giờ. '
        + 'Cần gấp hơn, gọi ngay 0986 212 354.';
      form.reset();
    });
  }
})();
