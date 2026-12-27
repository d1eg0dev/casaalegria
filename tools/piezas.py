# -*- coding: utf-8 -*-
"""Piezas con las que se arman las páginas. Cada una recibe los dos idiomas."""
from iconos import icono

COL = "(max-width:860px) 92vw, 720px"     # foto junto a texto
ANCHA = "(max-width:1400px) 92vw, 1280px"  # foto a todo el ancho
MEDIA = "(max-width:640px) 92vw, 630px"   # mitad del ancho
CUARTO = "(max-width:640px) 92vw, (max-width:1020px) 46vw, 300px"


def t(es, en):
    return f'<span class="es">{es}</span><span class="en">{en}</span>'


def p(es, en, clase=""):
    c = f" {clase}" if clase else ""
    return f'<p class="es{c}">{es}</p><p class="en{c}">{en}</p>'


def img(n, alt_en, tam=ANCHA, zoom=True, prisa=False):
    b = f"images/w/alegria-{n:02d}"
    z = ' class="z"' if zoom else ""
    c = 'fetchpriority="high"' if prisa else 'loading="lazy" decoding="async"'
    return (f'<img{z} src="images/alegria-{n:02d}.jpg" srcset="{b}-800.webp 800w, {b}-1600.webp 1600w, '
            f'images/alegria-{n:02d}.jpg 2500w" sizes="{tam}" width="2500" height="1667" alt="{alt_en}" {c}>')


def foto(n, alt, tam=ANCHA, zoom=True):
    return f'<figure class="foto">{img(n, alt, tam, zoom)}</figure>'


def par(a, b):
    return f'<div class="par">{foto(*a, MEDIA)}{foto(*b, MEDIA)}</div>'


def cab(es, en, cuerpo="", nivel="h2"):
    return f'<div class="cab"><{nivel}>{t(es, en)}</{nivel}>{cuerpo}</div>'


def duo(media, es, en, cuerpo, dato=None, der=False, ident="", nivel="h2"):
    d = f'<p class="dato">{t(*dato)}</p>' if dato else ""
    i = f' id="{ident}"' if ident else ""
    h = f"<{nivel}>{t(es, en)}</{nivel}>" if es else ""
    return (f'<div class="duo{" der" if der else ""}"{i}>{media}'
            f'<div class="txt">{h}{d}{cuerpo}</div></div>')


def rejilla(items, clase=""):
    """items: (icono, título es, texto es, título en, texto en)"""
    filas = "\n".join(
        f'  <li>{icono(i)}<b>{t(tes, ten)}</b>{p(es, en)}</li>' for i, tes, es, ten, en in items)
    return f'<ul class="ico {clase}">\n{filas}\n</ul>'


_FL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{}"/></svg>'


def carrusel(fotos, es, en, tam=ANCHA):
    figs = "\n".join("    " + foto(n, a, tam) for n, a in fotos)
    return f"""<div class="car" role="group">
  <div class="car-t">
{figs}
  </div>
  <div class="car-pie"><span>{t(es, en)}</span>
    <div class="car-nav"><button class="car-p" type="button" aria-label="Previous photo">{_FL.format("M14.500 5 7.500 12l7 7")}</button><span class="car-num"></span><button class="car-n" type="button" aria-label="Next photo">{_FL.format("M9.500 5l7 7-7 7")}</button></div>
  </div>
</div>"""
