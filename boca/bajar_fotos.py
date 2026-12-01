"""Baja las fotos del libro de Boca desde Wikimedia Commons, con su crédito.

Lee boca/fotos.txt, una línea por foto:
    clave=Título de un artículo de Wikipedia (en español; «en:Título» para la inglesa)  -> usa la foto principal del artículo
    clave=file:https://upload.wikimedia.org/...                                       -> usa ese archivo
Guarda boca/img/<clave>.jpg|png y escribe boca/img/creditos.json con «autor · licencia · archivo».
No vuelve a bajar lo que ya existe. Corre en GitHub Actions (el entorno de Claude tiene Wikimedia limitado).
"""
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
IMG = AQUI / "img"
UA = "LulaLibroBoca/1.0 (https://github.com/morenoluana/lula; libro personal)"


def pedir(url, intentos=5):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for i in range(intentos):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404 or i == intentos - 1:
                raise
            time.sleep(3 * (i + 1))
        except Exception:
            if i == intentos - 1:
                raise
            time.sleep(3 * (i + 1))


def limpio(t):
    t = re.sub(r"<[^>]+>", "", t or "")
    return re.sub(r"\s+", " ", t).strip()


def info_archivo(nombre):
    """Datos de Commons de un archivo: url de miniatura de 960 px, autor y licencia."""
    q = {"action": "query", "format": "json", "prop": "imageinfo", "titles": "File:" + nombre,
         "iiprop": "url|extmetadata|mime|size", "iiurlwidth": "960"}
    for api in ("https://commons.wikimedia.org/w/api.php", "https://es.wikipedia.org/w/api.php", "https://en.wikipedia.org/w/api.php"):
        d = json.loads(pedir(api + "?" + urllib.parse.urlencode(q)))
        for p in d.get("query", {}).get("pages", {}).values():
            ii = (p.get("imageinfo") or [None])[0]
            if ii:
                meta = ii.get("extmetadata", {})
                autor = limpio(meta.get("Artist", {}).get("value")) or "autor desconocido"
                if len(autor) > 60:
                    autor = autor[:57] + "…"
                lic = limpio(meta.get("LicenseShortName", {}).get("value")) or "ver licencia"
                return ii.get("thumburl") or ii["url"], ii.get("mime", ""), f"{autor} · {lic} · {nombre}"
    return None, None, None


def foto_de_articulo(titulo):
    lang = "es"
    if titulo.startswith("en:"):
        lang, titulo = "en", titulo[3:]
    d = json.loads(pedir(f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(titulo.replace(" ", "_"))))
    src = (d.get("originalimage") or {}).get("source")
    return src.split("?")[0] if src else None


def nombre_de_url(url):
    url = url.split("?")[0]
    m = re.search(r"/thumb/\w/\w\w/([^/]+)/", url)
    nombre = m.group(1) if m else url.rsplit("/", 1)[-1]
    return urllib.parse.unquote(nombre)


def main():
    IMG.mkdir(exist_ok=True)
    cred_path = IMG / "creditos.json"
    creditos = json.loads(cred_path.read_text(encoding="utf-8")) if cred_path.exists() else {}
    fallas = []
    for linea in (AQUI / "fotos.txt").read_text(encoding="utf-8").splitlines():
        if "=" not in linea:
            continue
        clave, valor = linea.split("=", 1)
        if any((IMG / (clave + e)).exists() for e in (".jpg", ".png")) and clave in creditos:
            continue
        try:
            url = valor[5:] if valor.startswith("file:") else foto_de_articulo(valor)
            if not url:
                print("sin foto:", clave)
                continue
            nombre = nombre_de_url(url)
            thumb, mime, cred = info_archivo(nombre)
            if not thumb:
                fallas.append(clave)
                continue
            ext = ".png" if "png" in (mime or "") else ".jpg"
            (IMG / (clave + ext)).write_bytes(pedir(thumb))
            creditos[clave] = cred
            print("ok:", clave, "←", nombre)
        except Exception as e:
            fallas.append(clave)
            print("error:", clave, e, file=sys.stderr)
        time.sleep(0.6)
    cred_path.write_text(json.dumps(creditos, ensure_ascii=False, indent=1), encoding="utf-8")
    print("fallaron:", fallas)


if __name__ == "__main__":
    main()
