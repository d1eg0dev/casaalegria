#!/usr/bin/env python3
"""Deja cualquier imagen de images/ en la convención del estudio.

2500 px de ancho máximo, JPEG calidad 82, progresivo, con la rotación EXIF
ya aplicada y el color convertido a sRGB. Sólo toca lo que hace falta, así
que correrlo dos veces no degrada nada: una foto que ya cumple se queda
exactamente como está.

Existe porque el dueño sube fotos desde el CMS tal como salen de la cámara.
Sin esto, el sitio se llena de archivos de 20 MB y deja de cargar rápido.
"""
import hashlib
import io
import json
import pathlib
import sys

from PIL import Image, ImageCms, ImageOps

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CARPETA = RAIZ / "images"
ANCHO_MAX = 2500
CALIDAD = 82
# Si ya mide menos del máximo y pesa poco, no vale la pena volver a
# comprimirla: cada recompresión de un JPEG pierde un poco de calidad.
PESO_OK = 1_100_000

SRGB = ImageCms.createProfile("sRGB")


def necesita(ruta: pathlib.Path) -> bool:
    try:
        with Image.open(ruta) as im:
            ancho = im.size[0]
            rotada = im.getexif().get(274, 1) not in (1, None)
    except Exception as e:
        print(f"  no se pudo leer {ruta.name}: {e}", file=sys.stderr)
        return False
    return ancho > ANCHO_MAX or rotada or ruta.stat().st_size > PESO_OK


def optimiza(ruta: pathlib.Path) -> str:
    antes = ruta.stat().st_size
    with Image.open(ruta) as im:
        im.draft("RGB", (ANCHO_MAX + 200, ANCHO_MAX + 200))
        im = ImageOps.exif_transpose(im)
        icc = im.info.get("icc_profile")
        if icc:
            try:
                origen = ImageCms.ImageCmsProfile(io.BytesIO(icc))
                im = ImageCms.profileToProfile(im, origen, SRGB, outputMode="RGB")
            except Exception:
                im = im.convert("RGB")
        else:
            im = im.convert("RGB")

        w, h = im.size
        if w > ANCHO_MAX:
            im = im.resize((ANCHO_MAX, round(h * ANCHO_MAX / w)), Image.LANCZOS)
        im.save(ruta, "JPEG", quality=CALIDAD, progressive=True, optimize=True)

    despues = ruta.stat().st_size
    return f"  {ruta.name}: {antes // 1024} KB → {despues // 1024} KB"


def ligeras() -> None:
    """Versiones WebP de 800 y 1600 px en images/w/, para que un teléfono no
    baje la foto de 2500. Un registro de huellas evita rehacer las que no
    cambiaron."""
    destino = CARPETA / "w"
    destino.mkdir(exist_ok=True)
    registro = destino / "huellas.json"
    huellas = json.loads(registro.read_text()) if registro.exists() else {}
    nuevas = 0
    for ruta in sorted(CARPETA.glob("alegria-*.jpg")):
        h = hashlib.sha1(ruta.read_bytes()).hexdigest()
        salidas = {a: destino / f"{ruta.stem}-{a}.webp" for a in (800, 1600)}
        if huellas.get(ruta.stem) == h and all(s.exists() for s in salidas.values()):
            continue
        with Image.open(ruta) as im:
            im = im.convert("RGB")
            for ancho, salida in salidas.items():
                w = min(ancho, im.width)
                im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(
                    salida, "WEBP", quality=80, method=5)
        huellas[ruta.stem] = h
        nuevas += 1
    registro.write_text(json.dumps(huellas, indent=1, sort_keys=True) + "\n")
    print(f"{nuevas} foto(s) con versiones ligeras nuevas.")


def main() -> int:
    if not CARPETA.is_dir():
        print("No hay carpeta images/.")
        return 0

    # Las PNG y HEIC que lleguen se convierten a JPEG: el sitio sólo sirve JPEG.
    for ruta in sorted(CARPETA.iterdir()):
        if ruta.suffix.lower() in (".png", ".heic", ".heif", ".webp"):
            try:
                with Image.open(ruta) as im:
                    im = ImageOps.exif_transpose(im).convert("RGB")
                    destino = ruta.with_suffix(".jpg")
                    im.save(destino, "JPEG", quality=CALIDAD, progressive=True, optimize=True)
                ruta.unlink()
                print(f"  {ruta.name} → {destino.name}")
            except Exception as e:
                print(f"  no se pudo convertir {ruta.name}: {e}", file=sys.stderr)

    tocadas = 0
    for ruta in sorted(CARPETA.glob("*.jpg")) + sorted(CARPETA.glob("*.jpeg")):
        if necesita(ruta):
            print(optimiza(ruta))
            tocadas += 1

    ligeras()
    print(f"{tocadas} imagen(es) optimizada(s)." if tocadas else "Todas las imágenes ya cumplen.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
