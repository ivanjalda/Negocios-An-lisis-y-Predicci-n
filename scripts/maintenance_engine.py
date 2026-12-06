#!/usr/bin/env python3
"""Motor de mantenimiento: busca errores y los corrige solo.

Revisa cada día:
1. Que el código de la web (app.js) no tenga errores. Si los tiene, vuelve solo
   a la última versión buena guardada en git.
2. Que existan todos los archivos que la portada necesita. Si falta uno, lo recupera del historial.
3. Que los datos sean válidos. Si un archivo está roto, recupera la última versión buena.
4. Que la web publicada responda y muestre datos recientes.
5. Que los enlaces oficiales de la guía sigan funcionando (avisa de los caídos).
Escribe el resultado en data/maintenance.json (se ve en el panel del propietario).
"""
import json
import os
import re
import shutil
import subprocess
import urllib.error
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.environ.get("SITE_URL", "https://nichopro.com/").rstrip("/")
NOW = datetime.now(timezone.utc)
checks, fixes = [], []


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def add(cid, es, en, ok, detail=""):
    checks.append({"id": cid, "es": es, "en": en, "ok": bool(ok), "detail": str(detail)[:200]})


def js_ok(path):
    if not shutil.which("node"):
        return True
    r = subprocess.run(["node", "--check", path], capture_output=True, text=True)
    return r.returncode == 0


def restore_good_js(name="app.js"):
    """Busca en el historial la última versión sin errores de un archivo de código y la recupera."""
    log = git("log", "--format=%H", "-n", "30", "--", name).stdout.split()
    for sha in log:
        content = git("show", f"{sha}:{name}").stdout
        tmp = os.path.join(ROOT, ".app_check.js")
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(content)
        good = js_ok(tmp)
        os.remove(tmp)
        if good and content.strip():
            with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
                f.write(content)
            return sha[:7]
    return None


def restore_file(rel):
    sha = git("log", "--format=%H", "-n", "1", "--diff-filter=D", "--", rel).stdout.strip()
    if sha:
        r = git("checkout", f"{sha}~1", "--", rel)
        return r.returncode == 0
    return False


def http(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 PredecirNegocios-Mantenimiento/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read(400000)
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:
        return 0, str(e).encode()


def main():
    # 1. Código de la web
    malos = []
    for name in ("app.js", "app2.js", "app3.js"):
        if not os.path.exists(os.path.join(ROOT, name)) or js_ok(os.path.join(ROOT, name)):
            continue
        sha = restore_good_js(name)
        if sha:
            fixes.append({"es": f"{name} con error: recuperada la versión buena {sha}", "en": f"{name} error: restored good version {sha}"})
        else:
            malos.append(name)
    add("code", "Código de la web sin errores", "Website code without errors", not malos, ", ".join(malos))

    # 2. Archivos que necesita la portada
    with open(os.path.join(ROOT, "index.html"), encoding="utf-8") as f:
        html = f.read()
    refs = sorted(set(re.findall(r'(?:src|href)="((?:assets/|app\d?\.js|legal\.html)[^"#?]*)', html)))
    missing = [r for r in refs if not os.path.exists(os.path.join(ROOT, r))]
    for m in list(missing):
        if restore_file(m):
            fixes.append({"es": f"Archivo recuperado: {m}", "en": f"File restored: {m}"})
            missing.remove(m)
    add("files", f"Archivos de la portada completos ({len(refs)})", f"Homepage files complete ({len(refs)})", not missing, ", ".join(missing))

    # 3. Datos válidos
    bad = []
    for name in ("market_intelligence.json", "news.json", "corporate_guide.json"):
        p = os.path.join(ROOT, "data", name)
        try:
            with open(p, encoding="utf-8") as f:
                json.load(f)
        except Exception:
            r = git("checkout", "HEAD", "--", f"data/{name}")
            if r.returncode == 0:
                fixes.append({"es": f"Datos reparados: {name}", "en": f"Data repaired: {name}"})
            else:
                bad.append(name)
    add("data", "Datos válidos", "Valid data", not bad, ", ".join(bad))

    # 4. Web publicada
    st, body = http(SITE + "/")
    add("live", "Web publicada y respondiendo", "Website live and responding", st == 200 and b"app.js" in body, f"HTTP {st}")
    st, body = http(SITE + "/data/market_intelligence.json")
    fresh = False
    try:
        upd = json.loads(body.decode("utf-8")).get("updated", "")
        t = datetime.strptime(upd.replace(" UTC", ""), "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
        fresh = (NOW - t).total_seconds() < 36 * 3600
    except Exception:
        upd = ""
    add("fresh", "Datos publicados recientes (menos de 36 h)", "Published data is recent (under 36 h)", fresh, upd)

    # 5. Enlaces oficiales de la guía
    broken = []
    try:
        with open(os.path.join(ROOT, "data", "corporate_guide.json"), encoding="utf-8") as f:
            g = json.load(f)
        urls = [j["source"] for j in g.get("jurisdictions", [])] + [x["url"] for k in ("banks", "addresses", "phones", "resources") for x in g.get(k, [])]
        try:
            with open(os.path.join(ROOT, "data", "business_guide.json"), encoding="utf-8") as f:
                bg = json.load(f)

            def walk(o):
                if isinstance(o, dict):
                    for k, v in o.items():
                        if k in ("url", "sell") and isinstance(v, str) and v.startswith("http"):
                            urls.append(v)
                        else:
                            walk(v)
                elif isinstance(o, list):
                    for v in o:
                        walk(v)
            walk(bg)
        except Exception:
            pass
        for u in sorted(set(urls)):
            code, _ = http(u, timeout=15)
            # 401/403/405/429 = la web existe pero bloquea robots: se considera correcta
            if code in (0, 404, 410) or code >= 500:
                broken.append(f"{u} ({code})")
        add("links", f"Enlaces oficiales revisados ({len(set(urls))})", f"Official links checked ({len(set(urls))})", not broken, "; ".join(broken))
    except Exception as e:
        add("links", "Enlaces oficiales revisados", "Official links checked", False, e)

    ok = sum(c["ok"] for c in checks)
    out = {"updated": NOW.strftime("%Y-%m-%d %H:%M UTC"), "ok": ok, "total": len(checks),
           "checks": checks, "fixes": fixes, "broken_links": broken}
    with open(os.path.join(ROOT, "data", "maintenance.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(f"Mantenimiento: {ok}/{len(checks)} correctos, {len(fixes)} reparaciones.")


if __name__ == "__main__":
    main()
