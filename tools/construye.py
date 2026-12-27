#!/usr/bin/env python3
"""Arma las páginas interiores de Casa Alegría.

Escribe HTML estático plano: no hay build en producción ni dependencias en el
sitio. Esto existe sólo para que el encabezado y el pie no se copien a mano en
cinco archivos y se desincronicen. Si editas el encabezado, córrelo otra vez:

    python3 tools/construye.py

index.html NO se toca aquí: tiene su propio hero y sus datos estructurados.
"""
import pathlib, re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
WA = "https://wa.me/523151300013"
IG = "https://www.instagram.com/casaalegriacareyes/"
SITIO = "https://casaalegria.mx"

PAGS = [
    ("la-casa.html",    "La casa",         "The House"),
    ("las-suites.html", "Las suites",      "The Suites"),
    ("servicios.html",  "Mesa y servicio", "Dining"),
    ("careyes.html",    "Careyes",         "Careyes"),
]


def nav(actual):
    out = []
    for arch, es, en in PAGS:
        aq = ' aria-current="page"' if arch == actual else ''
        out.append(f'    <a href="{arch}"{aq}><span class="lang es">{es}</span><span class="lang en">{en}</span></a>')
    return "\n".join(out)


def menu(actual):
    out = ['  <a class="mlink" href="./"><span class="lang es">Inicio</span><span class="lang en">Home</span></a>']
    for arch, es, en in PAGS:
        en_largo = {"Dining": "Dining &amp; Services", "Careyes": "Beyond the House"}.get(en, en)
        out.append(f'  <a class="mlink" href="{arch}"><span class="lang es">{es}</span><span class="lang en">{en_largo}</span></a>')
    out.append('  <a class="mlink" href="index.html#reservar"><span class="lang es">Reservar</span><span class="lang en">Enquire</span></a>')
    return "\n".join(out)


CABEZA = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{sitio}/{arch}">
<meta property="og:type" content="article">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{sitio}/images/{og}">
<meta property="og:url" content="{sitio}/{arch}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{sitio}/images/{og}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="sitio.css">
</head>
<body>

<header id="hd">
  <button class="burger" id="burger" aria-label="Menu"><span></span><span></span><span></span></button>
  <nav class="navh">
{nav}
  </nav>
  <a class="brand" href="./">Casa Alegría<span>Playa Rosa · Careyes</span></a>
  <div class="nr">
    <div class="langsw">
      <button data-l="es">ES</button><i>/</i><button data-l="en" class="on">EN</button>
    </div>
    <a class="btn btn-cta" href="index.html#reservar"><span class="lang es">Reservar</span><span class="lang en">Enquire</span></a>
  </div>
</header>

<nav id="mm" aria-hidden="true">
  <button id="mmX">Cerrar / Close</button>
{menu}
  <div class="mm-foot">
    <a href="{wa}">WhatsApp</a><i>·</i>
    <a href="{ig}">Instagram</a>
  </div>
</nav>

<div class="hero">
  <img src="images/{heroimg}" alt="{heroalt}" fetchpriority="high">
  <div class="hero-in">
    <h1><span class="lang es">{h1es}</span><span class="lang en">{h1en}</span></h1>
  </div>
</div>
"""

PIE = """
<section class="band-dark" style="padding:clamp(64px,8vw,110px) 0">
  <div class="wrap-n" style="text-align:center">
    <div class="eyebrow"><span class="lang es">Reservar</span><span class="lang en">Enquire</span></div>
    <h2 style="margin-bottom:18px"><span class="lang es">Cuéntanos tus fechas</span><span class="lang en">Tell us your dates</span></h2>
    <p class="lead" style="margin-bottom:30px">
      <span class="lang es">Te respondemos el mismo día con disponibilidad y tarifas.</span>
      <span class="lang en">We come back the same day with availability and rates.</span>
    </p>
    <a class="btn btn-brand" href="index.html#reservar"><span class="lang es">Solicitar fechas</span><span class="lang en">Check dates</span></a>
  </div>
</section>

<footer>
  <div class="wrap">
    <div class="fgrid">
      <div class="fbrand">
        <div class="fw">Casa Alegría</div>
        <p class="lang es">Villa privada de cuatro suites en Playa Rosa, Careyes, Jalisco, México.</p>
        <p class="lang en">A private four-suite villa in Playa Rosa, Careyes, Jalisco, Mexico.</p>
      </div>
      <div>
        <h5><span class="lang es">La casa</span><span class="lang en">The house</span></h5>
        <ul>
          <li><a href="la-casa.html"><span class="lang es">La casa</span><span class="lang en">The House</span></a></li>
          <li><a href="las-suites.html"><span class="lang es">Las suites</span><span class="lang en">The Suites</span></a></li>
          <li><a href="servicios.html"><span class="lang es">Mesa y servicio</span><span class="lang en">Dining &amp; Services</span></a></li>
          <li><a href="careyes.html"><span class="lang es">Careyes</span><span class="lang en">Beyond the House</span></a></li>
        </ul>
      </div>
      <div>
        <h5><span class="lang es">Contacto</span><span class="lang en">Contact</span></h5>
        <ul>
          <li><a href="index.html#reservar"><span class="lang es">Reservar</span><span class="lang en">Enquire</span></a></li>
          <li><a href="{wa}">WhatsApp</a></li>
          <li><a href="{ig}">Instagram</a></li>
        </ul>
      </div>
    </div>
    <div class="fbot">
      <span>© <span id="yr">2027</span> Casa Alegría · Playa Rosa, Careyes, Jalisco</span>
      <span class="credit">
        <span class="lang es">Fotografía de </span><span class="lang en">Photography by </span>
        <a href="https://diananavas.com">Diana Navas</a>
      </span>
    </div>
  </div>
</footer>

<div id="lb" role="dialog" aria-modal="true">
  <button class="lb-x">Cerrar / Close</button>
  <button class="lb-nav lb-prev" aria-label="Previous">‹</button>
  <img alt="">
  <button class="lb-nav lb-next" aria-label="Next">›</button>
  <div class="lb-count"></div>
</div>

<script src="sitio.js"></script>
</body>
</html>
"""


def arma(arch, meta, cuerpo):
    html = CABEZA.format(nav=nav(arch), menu=menu(arch), wa=WA, ig=IG,
                         sitio=SITIO, arch=arch, **meta)
    html += cuerpo
    html += PIE.format(wa=WA, ig=IG)
    (RAIZ / arch).write_text(html, encoding="utf-8")
    return len(html)


if __name__ == "__main__":
    from paginas import PAGINAS
    for arch, (meta, cuerpo) in PAGINAS.items():
        n = arma(arch, meta, cuerpo)
        print(f"  {arch:18s} {n//1024} KB")
    print("listo")
