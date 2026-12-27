# -*- coding: utf-8 -*-
"""Iconos de línea, dibujados a mano en SVG.

Van en línea dentro del HTML, no como archivos ni como fuente de iconos:
son nueve, pesan nada, y así heredan el color del texto sin pedir una
petición extra al servidor.

Todos en una caja de 24, trazo de 1.25 y sin relleno, para que se vean
como una familia y no como nueve iconos de nueve lugares distintos.
"""

_ICONOS = {
    # terreno / extensión
    "terreno": '<path d="M12 3 3 8v8l9 5 9-5V8z"/><path d="M3 8l9 5 9-5M12 13v8"/>',
    # dos casas
    "casas": '<path d="M2 11l5-4 5 4v8H2z"/><path d="M12 13l5-4 5 4v6h-10"/><path d="M6 19v-4h2v4"/>',
    # cama
    "cama": '<path d="M3 17v-6h18v6"/><path d="M3 17v2M21 17v2M3 11V7"/><path d="M7 11V9a1 1 0 0 1 1-1h3a1 1 0 0 1 1 1v2"/>',
    # alberca
    "alberca": '<path d="M3 18c1.8 0 1.8-1.4 3.6-1.4S8.4 18 10.2 18s1.8-1.4 3.6-1.4S15.6 18 17.4 18s1.8-1.4 3.6-1.4"/><path d="M7 14V5a2 2 0 0 1 4 0M13 14V5a2 2 0 0 1 4 0"/><path d="M7 9h4M13 9h4"/>',
    # palapa
    "palapa": '<path d="M12 4 3 11h18z"/><path d="M7 11v9M17 11v9"/><path d="M5 15h14"/>',
    # fogón
    "fuego": '<path d="M12 3c2.5 3 4 5 4 7.5a4 4 0 0 1-8 0C8 8.6 9 7 10 6c0 1.6 1 2.4 2 2.4S12 5 12 3z"/><path d="M4 20h16"/>',
    # equipo / servicio
    "equipo": '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-5 6-5s6 1.7 6 5"/><path d="M16 6a3 3 0 0 1 0 6M18 20c0-2.4-1-4-2.5-4.6"/>',
    # cocina
    "mesa": '<path d="M4 7h16"/><path d="M6 7v3a6 6 0 0 0 12 0V7"/><path d="M12 16v5M8 21h8"/>',
    # wifi
    "wifi": '<path d="M5 12.5a9 9 0 0 1 14 0"/><path d="M8 15.5a5 5 0 0 1 8 0"/><circle cx="12" cy="19" r="1"/>',
    # playa
    "playa": '<path d="M3 20c2 0 2-1.3 4-1.3S9 20 11 20s2-1.3 4-1.3S17 20 19 20"/><path d="M12 16V8"/><path d="M5 8c2-4 12-4 14 0z"/>',
    # traslados
    "avion": '<path d="M10.2 3.3a1.6 1.6 0 0 1 3.1 0l1.1 6 6.3 3.6v2l-6.6-1.9-.9 4.4 2.4 1.8v1.5l-3.8-1-3.8 1v-1.5l2.4-1.8-.9-4.4L2.9 15v-2l6.3-3.6z"/>',
    "coche": '<path d="M4 16v2.5M20 16v2.5"/><path d="M3 15.5v-3l1.8-4.2A2 2 0 0 1 6.6 7h10.8a2 2 0 0 1 1.8 1.3L21 12.5v3z"/><path d="M3 12.5h18"/><circle cx="7" cy="15.5" r="1.1"/><circle cx="17" cy="15.5" r="1.1"/>',
    "jet": '<path d="M2 12h5l3-5h2l-1.6 5H16l2-2.6h1.8L18.4 12l1.4 2.6H18L16 12h-5.6l1.6 5h-2l-3-5H2z"/>',
    # momentos del día
    "amanecer": '<path d="M3 18h18M5.6 18a6.4 6.4 0 0 1 12.8 0"/><path d="M12 5v2.6M5.3 8.3l1.8 1.8M18.7 8.3l-1.8 1.8M2 21h20"/>',
    "sol": '<circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.4M12 19.1v2.4M4.2 4.2l1.7 1.7M18.1 18.1l1.7 1.7M2.5 12h2.4M19.1 12h2.4M4.2 19.8l1.7-1.7M18.1 5.9l1.7-1.7"/>',
    "hamaca": '<path d="M3 7v10M21 7v10"/><path d="M3 9c5 6 13 6 18 0"/><path d="M8.5 11.6 7 8M15.5 11.6 17 8"/>',
    "luna": '<path d="M20 14.5A8.2 8.2 0 0 1 9.5 4 8.3 8.3 0 1 0 20 14.5z"/><path d="M17 4.5l.6 1.6 1.6.6-1.6.6-.6 1.6-.6-1.6-1.6-.6 1.6-.6z"/>',
    # actividades
    "ola": '<path d="M2 16c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2"/><path d="M2 20c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2"/><path d="M6 11c0-3 2.7-5 6-5s6 2 6 5"/>',
    "tortuga": '<ellipse cx="12" cy="13" rx="6" ry="5"/><path d="M12 8v10M7 11l10 4M7 15l10-4"/><path d="M12 5a2 2 0 0 1 0 3M5 17l-2 2M19 17l2 2"/>',
    "caballo": '<path d="M5 20c0-5 3-8 7-8h3l3-4 2 2-2 4v6"/><path d="M15 12l-2-5-4-2 1 3-3 1"/>',
    "polo": '<circle cx="7" cy="18" r="2"/><path d="M9 17 19 5"/><path d="M4 21h16"/>',
    "bienestar": '<circle cx="12" cy="6" r="2"/><path d="M12 8v6"/><path d="M7 11l10 0M9 20l3-6 3 6"/>',
    # arquitectura
    "arco": '<path d="M4 21V10a8 8 0 0 1 16 0v11"/><path d="M9 21v-9a3 3 0 0 1 6 0v9"/>',
    # terraza
    "terraza": '<path d="M3 10h18"/><path d="M5 10v10M19 10v10"/><path d="M3 10l9-6 9 6"/><path d="M9 20v-5h6v5"/>',
}


def icono(nombre: str) -> str:
    d = _ICONOS.get(nombre)
    if d is None:
        raise KeyError(f"icono desconocido: {nombre}")
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'


def feat(nombre: str, titulo_es: str, cuerpo_es: str, titulo_en: str, cuerpo_en: str) -> str:
    """Una celda de la rejilla de características, en los dos idiomas."""
    sv = icono(nombre)
    return (
        f'      <li class="lang es">{sv}<div><b>{titulo_es}</b>{cuerpo_es}</div></li>\n'
        f'      <li class="lang en">{sv}<div><b>{titulo_en}</b>{cuerpo_en}</div></li>'
    )


def carrusel(fotos, pie_es="", pie_en="") -> str:
    """fotos: lista de (archivo, alt)."""
    figs = "\n".join(
        f'      <figure><img class="z" src="images/{f}" alt="{a}" loading="lazy"></figure>'
        for f, a in fotos
    )
    pie = ""
    if pie_es or pie_en:
        pie = (f'\n    <div class="car-cap"><span class="lang es">{pie_es}</span>'
               f'<span class="lang en">{pie_en}</span></div>')
    return f"""  <div class="car">
    <div class="car-t">
{figs}
    </div>
    <button class="car-b car-p" type="button" aria-label="Anterior">‹</button>
    <button class="car-b car-n" type="button" aria-label="Siguiente">›</button>
  </div>
  <div class="car-d"></div>{pie}"""
