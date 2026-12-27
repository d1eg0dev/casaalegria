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

/* ── Tarifas ──
   Se leen de data/tarifas.json en vez de ir escritas en el HTML, para que
   el dueño las cambie desde el CMS sin tocar ninguna página. Si el archivo
   no está o una temporada no tiene precio, se muestra "a consultar" en vez
   de un hueco o un cero. */
(function () {
  'use strict';
  var cont = document.getElementById('tarifas');
  if (!cont) return;

  function esEs() { return document.documentElement.lang === 'es'; }

  fetch('data/tarifas.json', { cache: 'no-cache' })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (d) {
      var moneda = d.moneda || 'USD';
      var filas = (d.temporadas || []).map(function (t) {
        var precio = (t.noche === null || t.noche === undefined || t.noche === '')
          ? '<span class="t-v" data-es="A consultar" data-en="On request"></span>'
          : '<span class="t-v">' + moneda.replace('USD', '$').replace('MXN', '$') +
            Number(t.noche).toLocaleString('en-US') + '</span>';
        var minimo = (t.min_noches)
          ? '<div class="t-m" data-es="Mínimo ' + t.min_noches + ' noches" data-en="' + t.min_noches + '-night minimum"></div>'
          : '<div class="t-m">' + moneda + '</div>';
        return '<div class="tarifa">' +
          '<div><div class="t-n" data-es="' + (t.es || '') + '" data-en="' + (t.en || '') + '"></div>' +
          '<div class="t-c" data-es="' + (t.cuando_es || '') + '" data-en="' + (t.cuando_en || '') + '"></div></div>' +
          '<div class="t-p">' + precio + minimo + '</div></div>';
      }).join('');
      cont.innerHTML = filas;
      var nota = document.getElementById('tarifas-nota');
      if (nota) { nota.dataset.es = d.nota_es || ''; nota.dataset.en = d.nota_en || ''; }
      pinta();
    })
    .catch(function () {
      cont.innerHTML = '<div class="tarifa"><div class="t-n" data-es="Tarifas a consultar" data-en="Rates on request"></div></div>';
      pinta();
    });

  function pinta() {
    var k = esEs() ? 'es' : 'en';
    document.querySelectorAll('#tarifas [data-es],#tarifas-nota[data-es]').forEach(function (el) {
      el.textContent = el.dataset[k] || '';
    });
  }
  // Volver a pintar cuando cambie el idioma.
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
})();

/* ── Carrusel ──
   Sin librería: scroll-snap hace el trabajo y el teclado y el dedo
   funcionan solos. Las flechas y los puntos son encima de eso. */
(function () {
  'use strict';
  document.querySelectorAll('.car').forEach(function (car) {
    var pista = car.querySelector('.car-t');
    if (!pista) return;
    var fotos = [].slice.call(pista.children);
    if (fotos.length < 2) {
      car.querySelectorAll('.car-b,.car-d').forEach(function (e) { e.remove(); });
      return;
    }

    var prev = car.querySelector('.car-p'),
        next = car.querySelector('.car-n'),
        dots = car.querySelector('.car-d');

    if (dots) {
      fotos.forEach(function (_, i) {
        var b = document.createElement('button');
        b.type = 'button';
        b.setAttribute('aria-label', 'Foto ' + (i + 1));
        b.addEventListener('click', function () { ir(i); });
        dots.appendChild(b);
      });
    }

    function indice() {
      return Math.round(pista.scrollLeft / pista.clientWidth);
    }
    function ir(i) {
      pista.scrollTo({ left: i * pista.clientWidth, behavior: 'smooth' });
    }
    function pinta() {
      var i = indice();
      if (prev) prev.disabled = i <= 0;
      if (next) next.disabled = i >= fotos.length - 1;
      if (dots) [].slice.call(dots.children).forEach(function (b, n) {
        b.classList.toggle('on', n === i);
      });
    }

    if (prev) prev.addEventListener('click', function () { ir(indice() - 1); });
    if (next) next.addEventListener('click', function () { ir(indice() + 1); });
    pista.addEventListener('scroll', function () {
      clearTimeout(pista._t);
      pista._t = setTimeout(pinta, 90);
    }, { passive: true });
    window.addEventListener('resize', pinta);
    pinta();
  });
})();

/* ── Entradas al hacer scroll ──
   Un solo observador para todo: secciones, fotos y el mapa. Si el sistema
   pide menos movimiento, no se marca nada y todo queda visible. */
(function () {
  'use strict';
  var quieto = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var objetivos = document.querySelectorAll('section > .wrap, section > .wrap-n, .g-big, .duo-img, .mapbox, .car');
  if (quieto || !('IntersectionObserver' in window)) {
    objetivos.forEach(function (e) { e.classList.add('ver'); });
    return;
  }
  objetivos.forEach(function (e) { e.classList.add('rv'); });
  var obs = new IntersectionObserver(function (entradas) {
    entradas.forEach(function (en) {
      if (!en.isIntersecting) return;
      en.target.classList.add('ver');
      obs.unobserve(en.target);   // una sola vez: reanimar al volver marea
    });
  }, { rootMargin: '0px 0px -12% 0px', threshold: 0.08 });
  objetivos.forEach(function (e) { obs.observe(e); });
})();
