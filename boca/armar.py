"""Arma el libro de Boca: junta los capítulos de boca/partes/, pone fotos y QR, y genera el PDF.

Uso:  python3 boca/armar.py          (HTML + PDF)
      python3 boca/armar.py --html   (solo HTML)

- Fotos:   <figure class="foto" data-img="clave">…<figcaption>…</figcaption></figure>
           Si existe boca/img/clave.jpg|png se usa; si no, la figura se saca.
           Los créditos salen de boca/img/creditos.json (nombre del archivo en Wikimedia Commons).
- Fichas:  <div class="ficha" data-img="clave" data-ini="JR"> con un <div class="ft"></div> adentro.
- Videos:  <a class="video" data-q="búsqueda en YouTube" data-t="título corto"></a>
           Se convierte en un QR + link a la búsqueda en YouTube (no se rompe si borran un video).
- Índice:  se arma solo con las aperturas de capítulo y, después de un primer PDF, con el número de página.
"""
import html
import json
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

import segno

AQUI = Path(__file__).resolve().parent
PARTES = AQUI / "partes"
IMG = AQUI / "img"
SALIDA = AQUI / "boca.html"
PDF = AQUI / "boca.pdf"

creditos = {}
if (IMG / "creditos.json").exists():
    creditos = json.loads((IMG / "creditos.json").read_text(encoding="utf-8"))


def archivo_img(clave):
    for ext in (".jpg", ".png"):
        if (IMG / (clave + ext)).exists():
            return "img/" + clave + ext
    return None


def qr_svg(url):
    q = segno.make(url, error="m")
    svg = q.svg_inline(scale=1, border=1, dark="#061a45")
    return svg


def video(m):
    q = html.unescape(m.group(1))
    t = m.group(2)
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q)
    return (f'<a class="video" href="{html.escape(url)}">{qr_svg(url)}'
            f'<span class="play">▶ VIDEO</span><span class="vt">{t}</span></a>')


def foto(m):
    bloque = m.group(0)
    clave = re.search(r'data-img="([^"]+)"', bloque).group(1)
    src = archivo_img(clave)
    if not src:
        return ""
    cred = creditos.get(clave)
    credito = f'<span class="credito">Wikimedia Commons · {html.escape(cred)}</span>' if cred else '<span class="credito">Wikimedia Commons</span>'
    bloque = re.sub(r"<figure([^>]*)>", lambda x: f'<figure{x.group(1)}><img src="{src}" alt="">', bloque, count=1)
    bloque = bloque.replace("</figcaption>", credito + "</figcaption>", 1)
    return bloque


def ficha(m):
    abre = m.group(1)
    clave = re.search(r'data-img="([^"]*)"', abre)
    ini = re.search(r'data-ini="([^"]*)"', abre)
    src = archivo_img(clave.group(1)) if clave and clave.group(1) else None
    return abre, src, ini.group(1) if ini else ""


def poner_fichas(texto):
    def rep(m):
        abre, src, ini = ficha(m)
        ft = (f'<div class="ft" style="background-image:url(\'{src}\')"></div>' if src
              else f'<div class="ft"><span class="ini">{ini}</span></div>')
        return abre + ft
    return re.sub(r'(<div class="ficha"[^>]*>)\s*<div class="ft"></div>', rep, texto)


def aperturas_foto(texto):
    def rep(m):
        clave = m.group(1)
        src = archivo_img(clave)
        return f'<div class="foto-ap" style="background-image:url(\'{src}\')"></div>' if src else ""
    return re.sub(r'<div class="foto-ap" data-img="([^"]+)"></div>', rep, texto)


def indice(texto, paginas):
    items = []
    for m in re.finditer(r'<section class="apertura" id="([^"]+)">(.*?)</section>', texto, re.S):
        ident, cuerpo = m.group(1), m.group(2)
        num = re.search(r'<div class="num">([^<]*)</div>', cuerpo)
        tit = re.search(r"<h1>(.*?)</h1>", cuerpo, re.S)
        fec = re.search(r'<div class="fechas">([^<]*)</div>', cuerpo)
        p = paginas.get(ident, "")
        items.append(f'<li><span class="n">{num.group(1) if num else ""}</span>'
                     f'<a href="#{ident}">{re.sub("<[^>]+>", " ", tit.group(1)).strip()}</a>'
                     f'<span class="f">{fec.group(1) if fec else ""}</span><span class="p">{p}</span></li>')
    return "<ol>" + "\n".join(items) + "</ol>"


def armar(paginas=None):
    paginas = paginas or {}
    cuerpo = "\n".join(p.read_text(encoding="utf-8") for p in sorted(PARTES.glob("*.html")))
    cuerpo = re.sub(r'<a class="video" data-q="([^"]+)" data-t="([^"]*)"></a>', video, cuerpo)
    cuerpo = re.sub(r'<figure class="foto[^"]*"[^>]*data-img="[^"]+"[^>]*>.*?</figure>', foto, cuerpo, flags=re.S)
    cuerpo = poner_fichas(cuerpo)
    cuerpo = aperturas_foto(cuerpo)
    # marca invisible para ubicar cada capítulo en el PDF
    cuerpo = re.sub(r'(<section class="apertura" id="([^"]+)">)',
                    lambda m: m.group(1) + f'<span style="position:absolute;color:transparent;font-size:2pt">@@{m.group(2)}@@</span>',
                    cuerpo)
    cuerpo = cuerpo.replace("<!--INDICE-->", indice(cuerpo, paginas))
    doc = f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Boca: la historia completa</title>
<link rel="stylesheet" href="libro.css">
</head><body>
{cuerpo}
</body></html>"""
    SALIDA.write_text(doc, encoding="utf-8")
    return SALIDA


def paginas_de(pdf):
    from pypdf import PdfReader
    r = PdfReader(str(pdf))
    res = {}
    for i, pg in enumerate(r.pages, start=1):
        t = pg.extract_text() or ""
        for m in re.finditer(r"@@([\w-]+)@@", t):
            res.setdefault(m.group(1), i)
    return res


if __name__ == "__main__":
    armar()
    print("HTML:", SALIDA)
    if "--html" in sys.argv:
        sys.exit()
    subprocess.run(["node", str(AQUI / "pdf.mjs")], check=True)
    pags = paginas_de(PDF)
    armar(pags)
    subprocess.run(["node", str(AQUI / "pdf.mjs")], check=True)
    print("PDF:", PDF, "· capítulos ubicados:", len(pags))
