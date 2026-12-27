/* Casa Alegría · encabezado, menú, idioma y lightbox */
/* Marca el documento para que el CSS pueda ocultar lo que va a animarse.
   Si este archivo no carga, nada queda escondido. */
document.documentElement.classList.add('js');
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
    if (burger) burger.setAttribute('aria-expanded', v ? 'true' : 'false');
    if (v && mmX) mmX.focus();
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
    window.closeLb();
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
      lbImg.src = group[idx].src;
      lbImg.alt = group[idx].alt || '';
      lbCount.textContent = group.length > 1 ? (idx + 1) + ' / ' + group.length : '';
      lb.classList.toggle('solo', group.length < 2);
    }
    function openLb(img) {
      var scope = img.closest('.car, .par, .dia, main') || document;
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

/* ── Tarifas ──
   Salen de data/tarifas.json, que el dueño edita desde el CMS. Mientras
   ninguna temporada tenga precio, la sección completa queda oculta: tres
   renglones que dicen "a consultar" no le sirven a nadie. */
(function () {
  'use strict';
  var sec = document.getElementById('sec-tarifas'),
      cont = document.getElementById('tarifas');
  if (!sec || !cont) return;

  function dos(padre, etiqueta, es, en) {
    [['es', es], ['en', en]].forEach(function (x) {
      if (!x[1]) return;
      var e = document.createElement(etiqueta);
      e.className = x[0];
      e.textContent = x[1];
      padre.appendChild(e);
    });
  }
  fetch('data/tarifas.json', { cache: 'no-cache' })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (d) {
      var con = (d.temporadas || []).filter(function (t) { return Number(t.noche) > 0; });
      if (!con.length) return;
      con.forEach(function (t) {
        var fila = document.createElement('div'), izq = document.createElement('div'), der = document.createElement('div');
        fila.className = 'tarifa';
        dos(izq, 'b', t.es, t.en);
        dos(izq, 'small', t.cuando_es, t.cuando_en);
        var p = document.createElement('b');
        p.textContent = '$' + Number(t.noche).toLocaleString('en-US') + ' ' + (d.moneda || 'USD');
        der.appendChild(p);
        if (t.min_noches) dos(der, 'small', 'Mínimo ' + t.min_noches + ' noches', t.min_noches + '-night minimum');
        fila.appendChild(izq); fila.appendChild(der);
        cont.appendChild(fila);
      });
      dos(document.getElementById('tarifas-nota'), 'span', d.nota_es, d.nota_en);
      sec.hidden = false;
    })
    .catch(function () { /* sin archivo no hay sección */ });
})();

/* ── Formulario ──
   Sin destinatario configurado no se envía nada, y se dice claro: peor que
   no tener formulario es que alguien crea que su solicitud llegó. */
(function () {
  'use strict';
  var f = document.getElementById('resv');
  if (!f) return;
  var lle = f.elements.llegada, sal = f.elements.salida;
  var d = new Date(), hoy = new Date(d - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10);
  lle.min = sal.min = hoy;
  lle.addEventListener('change', function () {
    sal.min = lle.value || hoy;
    if (sal.value && sal.value < sal.min) sal.value = '';
  });
  f.addEventListener('submit', function (e) {
    if (f.dataset.activo === 'si') return;
    e.preventDefault();
    document.getElementById('aviso').hidden = false;
  });
})();

/* ── Carrusel ──
   scroll-snap hace el trabajo; las flechas y la cuenta van encima. */
document.querySelectorAll('.car').forEach(function (car) {
  'use strict';
  var pista = car.querySelector('.car-t'), n = pista.children.length,
      prev = car.querySelector('.car-p'), next = car.querySelector('.car-n'),
      num = car.querySelector('.car-num'), espera;
  function indice() { return Math.round(pista.scrollLeft / pista.clientWidth); }
  function ir(i) { pista.scrollTo({ left: i * pista.clientWidth, behavior: 'smooth' }); }
  function pinta() {
    var i = indice();
    prev.disabled = i <= 0;
    next.disabled = i >= n - 1;
    num.textContent = (i + 1) + ' / ' + n;
  }
  prev.addEventListener('click', function () { ir(indice() - 1); });
  next.addEventListener('click', function () { ir(indice() + 1); });
  pista.addEventListener('scroll', function () { clearTimeout(espera); espera = setTimeout(pinta, 70); }, { passive: true });
  window.addEventListener('resize', pinta);
  pinta();
});

/* ── Entradas al bajar ── */
(function () {
  'use strict';
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;
  var obs = new IntersectionObserver(function (entradas) {
    entradas.forEach(function (en) {
      if (!en.isIntersecting) return;
      en.target.classList.add('ver');
      obs.unobserve(en.target);
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
  document.querySelectorAll('main .cab, main .foto, main .car, main .txt, main .cols, main .ico > li, main .cierre, main .nota, main .via, .mapa').forEach(function (e) {
    if (e.parentElement.closest('.car')) return;   // el carrusel entra completo
    e.classList.add('rv');
    obs.observe(e);
  });
})();
