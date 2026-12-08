/* English Savant Books foundation books store — small, dependency-free behaviour */
(function () {
  'use strict';

  var STORE = window.STORE || {};
  var root = document.documentElement;

  /* ---------- language ---------- */
  function applyLang(lang) {
    var isAr = lang !== 'en';
    root.setAttribute('lang', isAr ? 'ar' : 'en');
    root.setAttribute('dir', isAr ? 'rtl' : 'ltr');
    var btns = document.querySelectorAll('[data-lang-toggle]');
    for (var i = 0; i < btns.length; i++) {
      btns[i].setAttribute('aria-label', isAr ? 'Switch to English' : 'التبديل للعربية');
      var label = btns[i].querySelector('[data-lang-label]');
      if (label) label.textContent = isAr ? 'EN' : 'ع';
    }
    try { localStorage.setItem('es_store_lang', isAr ? 'ar' : 'en'); } catch (e) {}
  }

  var saved = 'ar';
  try { saved = localStorage.getItem('es_store_lang') || 'ar'; } catch (e) {}
  applyLang(saved);

  document.addEventListener('click', function (e) {
    var t = e.target.closest ? e.target.closest('[data-lang-toggle]') : null;
    if (!t) return;
    e.preventDefault();
    applyLang(root.getAttribute('lang') === 'ar' ? 'en' : 'ar');
  });


  /* ---------- order links come from config.js ---------- */
  (function wireOrders() {
    var books = STORE.books || {};
    var links = document.querySelectorAll('[data-order]');
    for (var i = 0; i < links.length; i++) {
      var book = books[links[i].getAttribute('data-order')];
      if (book && book.order && book.order.url) links[i].setAttribute('href', book.order.url);
      links[i].setAttribute('target', '_blank');
      links[i].setAttribute('rel', 'noopener');
    }
  })();

  /* ---------- sample pages lightbox ---------- */
  var dlg = document.querySelector('dialog.lightbox');
  if (dlg) {
    var big = dlg.querySelector('img');
    document.addEventListener('click', function (e) {
      var btn = e.target.closest ? e.target.closest('[data-sample]') : null;
      if (btn) {
        big.src = btn.getAttribute('data-sample');
        big.alt = btn.getAttribute('data-sample-alt') || '';
        if (typeof dlg.showModal === 'function') dlg.showModal();
        else window.open(btn.getAttribute('data-sample'), '_blank');
        return;
      }
      if (e.target === dlg || (e.target.closest && e.target.closest('[data-close]'))) {
        dlg.close();
      }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && dlg.open) dlg.close();
    });
  }
})();
