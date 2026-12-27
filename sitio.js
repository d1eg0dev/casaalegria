/* Casa Alegría · encabezado, menú, idioma y lightbox */
(function () {
  'use strict';

  /* ── Encabezado al hacer scroll ── */
  var hd = document.getElementById('hd');
  function onScroll() {
    if (!hd) return;
    hd.classList.toggle('sc', window.scrollY > 60);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ── Menú ── */
  var mm = document.getElementById('mm'),
      burger = document.getElementById('burger'),
      mmX = document.getElementById('mmX');
  function openMenu(v) {
    if (!mm) return;
    mm.classList.toggle('open', v);
    mm.setAttribute('aria-hidden', v ? 'false' : 'true');
    document.body.classList.toggle('lock', v);
  }
  if (burger) burger.addEventListener('click', function () { openMenu(!mm.classList.contains('open')); });
  if (mmX) mmX.addEventListener('click', function () { openMenu(false); });
  if (mm) mm.addEventListener('click', function (e) {
    if (e.target.classList.contains('mlink') || e.target.closest('.mlink')) openMenu(false);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    openMenu(false);
    closeLb();
  });

  /* ── Idioma ── */
  function setLang(l) {
    document.documentElement.lang = l;
    try { localStorage.setItem('ca-lang', l); } catch (e) {}
    document.querySelectorAll('.langsw button').forEach(function (b) {
      b.classList.toggle('on', b.dataset.l === l);
    });
  }
  var saved = null;
  try { saved = localStorage.getItem('ca-lang'); } catch (e) {}
  if (!saved) saved = (navigator.language || 'en').toLowerCase().indexOf('es') === 0 ? 'es' : 'en';
  setLang(saved);
  document.querySelectorAll('.langsw button').forEach(function (b) {
    b.addEventListener('click', function () { setLang(b.dataset.l); });
  });

  /* ── Lightbox ── */
  var lb = document.getElementById('lb');
  if (lb) {
    var lbImg = lb.querySelector('img'),
        lbCount = lb.querySelector('.lb-count'),
        group = [], idx = 0;

    function show(i) {
      if (!group.length) return;
      idx = (i + group.length) % group.length;
      lbImg.src = group[idx].currentSrc || group[idx].src;
      lbImg.alt = group[idx].alt || '';
      lbCount.textContent = group.length > 1 ? (idx + 1) + ' / ' + group.length : '';
      lb.classList.toggle('solo', group.length < 2);
    }
    function openLb(img) {
      var scope = img.closest('.gal, .wrap, section') || document;
      group = [].slice.call(scope.querySelectorAll('img.z'));
      if (group.indexOf(img) < 0) group = [img];
      show(group.indexOf(img));
      lb.classList.add('open');
      document.body.classList.add('lock');
    }
    function closeLb() {
      lb.classList.remove('open');
      document.body.classList.remove('lock');
    }
    window.closeLb = closeLb;

    document.addEventListener('click', function (e) {
      var img = e.target.closest('img.z');
      if (img) { e.preventDefault(); openLb(img); }
    });
    lb.querySelector('.lb-x').addEventListener('click', closeLb);
    lb.querySelector('.lb-prev').addEventListener('click', function (e) { e.stopPropagation(); show(idx - 1); });
    lb.querySelector('.lb-next').addEventListener('click', function (e) { e.stopPropagation(); show(idx + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) closeLb(); });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'ArrowLeft') show(idx - 1);
      if (e.key === 'ArrowRight') show(idx + 1);
    });
  } else {
    window.closeLb = function () {};
  }

  /* ── Año en el pie ── */
  var yr = document.getElementById('yr');
  if (yr) yr.textContent = new Date().getFullYear();
})();
