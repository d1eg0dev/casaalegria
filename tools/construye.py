#!/usr/bin/env python3
"""Arma las seis páginas de Casa Alegría, el sitemap y el robots.

    python3 tools/construye.py

Escribe HTML estático: el sitio publicado no depende de nada de esto. Los
textos están en paginas.py, los datos de contacto en ajustes.py. No editar los
.html a mano, porque la siguiente corrida los reemplaza.
"""
import json
import pathlib

from ajustes import EN_REVISION, INSTAGRAM, SITIO, WHATSAPP
from paginas import FORMULARIO, PAGINAS
from piezas import cab, img, t

RAIZ = pathlib.Path(__file__).resolve().parent.parent

PAGS = [
    ("la-casa.html", "La casa", "The House"),
    ("las-suites.html", "Las suites", "The Suites"),
    ("servicios.html", "Mesa y servicio", "Dining"),
    ("careyes.html", "Careyes", "Careyes"),
    ("galeria.html", "Galería", "Gallery"),
]
FUENTES = "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500&family=Montserrat:wght@400;500;600&display=swap"


def redes():
    r = []
    if WHATSAPP:
        r.append(f'<a href="https://wa.me/{WHATSAPP}">WhatsApp</a>')
    if INSTAGRAM:
        r.append(f'<a href="https://www.instagram.com/{INSTAGRAM}/">Instagram</a>')
    return "".join(r)


def datos():
    return json.dumps({
        "@context": "https://schema.org", "@type": "LodgingBusiness", "name": "Casa Alegría",
        "description": PAGINAS["index.html"][0]["desc"], "url": SITIO + "/",
        "image": [f"{SITIO}/images/alegria-{n:02d}.jpg" for n in (24, 3)],
        "address": {"@type": "PostalAddress", "addressLocality": "Careyes", "addressRegion": "Jalisco", "addressCountry": "MX"},
        "numberOfRooms": 4,
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in
                           ("Saltwater infinity pool", "Air conditioning", "Wi-Fi", "Private cook", "Full staff")],
    }, ensure_ascii=False)


def arma(arch, m, cuerpo):
    ini = arch == "index.html"
    url = f"{SITIO}/" if ini else f"{SITIO}/{arch}"
    res = "#reservar" if ini else "index.html#reservar"
    nav = "\n".join(f'    <a href="{a}"{" aria-current=%spage%s" % (chr(34), chr(34)) if a == arch else ""}>{t(es, en)}</a>' for a, es, en in PAGS)
    menu = "\n".join(f'  <a class="mlink" href="{a}">{t(es, en)}</a>' for a, es, en in [("./", "Inicio", "Home"), *PAGS, (res, "Reservar", "Inquire")])
    r = redes()
    lugar = f'<p class="lugar">{t("Playa Rosa, Careyes. Costa del Pacífico, México", "Playa Rosa, Careyes. Mexico’s Pacific Coast")}</p>' if ini else ""
    boton = f'<a class="btn btn-foto" href="{res}">{t("Consultar fechas", "Check dates")}</a>' if ini else ""
    reservar = FORMULARIO if ini else f'''<section class="reservar">
<div class="cab"><h2>{t("Cuéntanos tus fechas", "Tell us your dates")}</h2>
<p class="lead">{t("Escríbenos y te respondemos con disponibilidad y tarifas.", "Send us a note and we will reply with availability and rates.")}</p>
<a class="btn btn-1" href="{res}">{t("Consultar fechas", "Check dates")}</a></div>
</section>'''
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{m["titulo"]}</title>
<meta name="description" content="{m["desc"]}">
{'<meta name="robots" content="noindex">' if EN_REVISION else ""}
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{m["titulo"]}">
<meta property="og:description" content="{m["desc"]}">
<meta property="og:image" content="{SITIO}/images/og-portada.jpg">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FUENTES}" rel="stylesheet">
<link rel="stylesheet" href="sitio.css?v=7">
{f'<script type="application/ld+json">{datos()}</script>' if ini else ""}
</head>
<body>

<header id="hd">
  <button class="burger" id="burger" type="button" aria-label="Menu" aria-controls="mm" aria-expanded="false"><span></span><span></span><span></span></button>
  <nav class="navh">
{nav}
  </nav>
  <a class="brand" href="./">Casa Alegría</a>
  <div class="nr">
    <div class="langsw"><button type="button" data-l="es" aria-label="Español">ES</button><button type="button" data-l="en" class="on" aria-label="English">EN</button></div>
    <a class="btn btn-foto" href="{res}">{t("Reservar", "Inquire")}</a>
  </div>
</header>

<nav id="mm" aria-hidden="true">
  <button id="mmX" type="button">{t("Cerrar", "Close")}</button>
{menu}
  {f'<div class="redes">{r}</div>' if r else ""}
</nav>

<div class="hero{" hero-1" if ini else ""}">
  {img(m["foto"], m["alt"], "100vw", zoom=False, prisa=True)}
  <div class="hero-in">{lugar}<h1>{t(*m["h1"])}</h1>{boton}</div>
</div>

<main>
{cuerpo}
</main>

{reservar}

<footer>
  <div class="fw">Casa Alegría</div>
  <nav>{"".join(f'<a href="{a}">{t(es, en)}</a>' for a, es, en in PAGS)}<a href="{res}">{t("Reservar", "Inquire")}</a>{r}</nav>
  <div class="fbot"><span>© <span id="yr">2026</span> Casa Alegría. Careyes, Jalisco, México</span>
  <span>{t("Fotografía de", "Photography by")} <a href="https://diananavas.com">Diana Navas</a></span>
  <span>{t("Sitio por", "Site by")} <a href="https://wdstudio.agency">WD Studio Agency</a></span></div>
</footer>

<div id="lb" role="dialog" aria-modal="true" aria-label="Photo">
  <button class="lb-x" type="button">{t("Cerrar", "Close")}</button>
  <img alt="">
  <button class="lb-nav lb-prev" type="button" aria-label="Previous">‹</button>
  <div class="lb-count"></div>
  <button class="lb-nav lb-next" type="button" aria-label="Next">›</button>
</div>

<script src="sitio.js?v=6"></script>
</body>
</html>
'''
    (RAIZ / arch).write_text(html, encoding="utf-8")
    return len(html)


if __name__ == "__main__":
    for arch, (meta, cuerpo) in PAGINAS.items():
        print(f"  {arch:18s} {arma(arch, meta, cuerpo) // 1024} KB")
    urls = "\n".join(f"  <url><loc>{SITIO}/{'' if a == 'index.html' else a}</loc></url>" for a in PAGINAS)
    (RAIZ / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    (RAIZ / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITIO}/sitemap.xml\n")
    print("listo")
