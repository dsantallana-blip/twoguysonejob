/* Two Guys One Job — shared site script.
 * - Mobile menu, photo lightbox, desktop click-to-copy phone.
 * - Quote form: submits to Netlify Forms with fetch; shows success ONLY after
 *   Netlify returns 2xx, and only then sends the GA4 `generate_lead` event.
 * - GA4 events: click_to_call, email_click, quote_form_start, generate_lead,
 *   quote_form_error. Page views come from the gtag config in <head>.
 */
(function () {
  'use strict';

  function track(name, params) {
    if (typeof window.gtag === 'function') {
      window.gtag('event', name, params || {});
    }
  }

  /* ── Mobile menu ─────────────────────────────── */
  var menuBtn = document.getElementById('menu-btn');
  var menu = document.getElementById('mm');
  if (menuBtn && menu) {
    menuBtn.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  /* ── Click tracking: phone and email ─────────── */
  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var where = a.getAttribute('data-loc') || (a.closest('header') ? 'header' : a.closest('footer') ? 'footer' : a.closest('.sticky-cta') ? 'sticky_bar' : 'body');
    if (href.indexOf('tel:') === 0) {
      track('click_to_call', { link_location: where, page_path: location.pathname });
      // Desktop: copy the number (most desktops cannot place calls)
      if (a.hasAttribute('data-copy') && !/Mobi|Android|iPhone|iPad/i.test(navigator.userAgent) && navigator.clipboard) {
        e.preventDefault();
        navigator.clipboard.writeText('2108272125').then(function () {
          var orig = a.innerHTML;
          a.innerHTML = '&#10003; Number copied: 210-827-2125';
          setTimeout(function () { a.innerHTML = orig; }, 2500);
        });
      }
    } else if (href.indexOf('mailto:') === 0) {
      track('email_click', { link_location: where, page_path: location.pathname });
    }
  });

  /* ── Lightbox ────────────────────────────────── */
  var lb = document.getElementById('lightbox');
  function closeLb() { if (lb) { lb.classList.remove('open'); document.body.style.overflow = ''; } }
  document.querySelectorAll('[data-lb]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      if (!lb) return;
      var srcs = btn.getAttribute('data-lb').split('|');
      var i1 = document.getElementById('lb-img1'), i2 = document.getElementById('lb-img2');
      i1.src = srcs[0]; i1.alt = btn.getAttribute('data-label') + ' (photo 1)';
      if (srcs[1]) { i2.src = srcs[1]; i2.alt = btn.getAttribute('data-label') + ' (photo 2)'; i2.style.display = 'block'; } else { i2.style.display = 'none'; }
      document.getElementById('lb-label').textContent = btn.getAttribute('data-label');
      lb.classList.add('open'); document.body.style.overflow = 'hidden';
    });
  });
  if (lb) {
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target.classList.contains('lightbox-close')) closeLb(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeLb(); });
  }

  /* ── Quote form (Netlify Forms) ──────────────── */
  document.querySelectorAll('form[name="quote"]').forEach(function (form) {
    var started = false;
    var src = form.querySelector('[name="source_page"]');
    if (src) src.value = location.pathname;

    form.addEventListener('input', function () {
      if (!started) { started = true; track('quote_form_start', { page_path: location.pathname }); }
    });

    form.addEventListener('submit', function (e) {
      if (!window.fetch || !window.URLSearchParams) return; // no-JS style fallback: normal POST
      e.preventDefault();
      var status = form.querySelector('.fstatus');
      var btn = form.querySelector('button[type="submit"]');
      if (!form.checkValidity()) { form.reportValidity(); return; }
      btn.disabled = true; btn.textContent = 'Sending…';
      status.className = 'fstatus'; status.textContent = '';
      var data = new URLSearchParams(new FormData(form)).toString();
      var svc = (form.querySelector('[name="service"]') || {}).value || '';
      var market = (form.querySelector('[name="market"]') || {}).value || '';

      fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: data })
        .then(function (res) {
          if (!res.ok) throw new Error('HTTP ' + res.status);
          form.querySelectorAll('.fgroup').forEach(function (g) { g.style.display = 'none'; });
          btn.style.display = 'none';
          status.className = 'fstatus ok';
          status.innerHTML = '<strong>Thanks — your request was received.</strong> We usually reply the same day. ' +
            'For a faster, more accurate quote, text photos of the job to <a href="tel:+12108272125">210-827-2125</a>.';
          status.setAttribute('tabindex', '-1'); status.focus();
          track('generate_lead', { form_name: 'quote', service: svc, market: market, page_path: location.pathname });
        })
        .catch(function (err) {
          btn.disabled = false; btn.textContent = 'Send My Quote Request →';
          status.className = 'fstatus err';
          status.innerHTML = '<strong>Sorry — your request did not go through.</strong> Nothing was sent. ' +
            'Please try again, or call/text <a href="tel:+12108272125">210-827-2125</a> or email ' +
            '<a href="mailto:dsantallana@twoguysonejob.org">dsantallana@twoguysonejob.org</a>.';
          track('quote_form_error', { error: String(err && err.message || err).slice(0, 80), page_path: location.pathname });
        });
    });
  });

  /* ── Footer year ─────────────────────────────── */
  var y = document.getElementById('yr');
  if (y) y.textContent = new Date().getFullYear();
})();
