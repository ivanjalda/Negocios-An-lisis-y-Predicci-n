#!/usr/bin/env python3
"""Motor de viabilidad de Predecir Negocios.

Descarga datos oficiales y gratuitos del Banco Mundial (API abierta, sin clave),
calcula una nota de 0 a 100 por indicador y la combina en el Indice de Viabilidad
por pais y por sector. Solo libreria estandar de Python.

Regla: si un dato no existe en la fuente oficial, se guarda como null ("Sin datos").
Si la descarga falla, se conserva el ultimo archivo bueno (nunca se publica vacio).
"""
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "market_intelligence.json")

COUNTRIES = {
    "USA": ("Estados Unidos", "United States"), "CAN": ("Canadá", "Canada"),
    "MEX": ("México", "Mexico"), "BRA": ("Brasil", "Brazil"), "ARG": ("Argentina", "Argentina"),
    "CHL": ("Chile", "Chile"), "COL": ("Colombia", "Colombia"), "PER": ("Perú", "Peru"),
    "URY": ("Uruguay", "Uruguay"), "PAN": ("Panamá", "Panama"), "CRI": ("Costa Rica", "Costa Rica"),
    "DOM": ("República Dominicana", "Dominican Republic"), "ESP": ("España", "Spain"),
    "PRT": ("Portugal", "Portugal"), "FRA": ("Francia", "France"), "DEU": ("Alemania", "Germany"),
    "ITA": ("Italia", "Italy"), "NLD": ("Países Bajos", "Netherlands"), "BEL": ("Bélgica", "Belgium"),
    "CHE": ("Suiza", "Switzerland"), "AUT": ("Austria", "Austria"), "IRL": ("Irlanda", "Ireland"),
    "GBR": ("Reino Unido", "United Kingdom"), "SWE": ("Suecia", "Sweden"), "NOR": ("Noruega", "Norway"),
    "DNK": ("Dinamarca", "Denmark"), "FIN": ("Finlandia", "Finland"), "POL": ("Polonia", "Poland"),
    "CZE": ("Chequia", "Czechia"), "ROU": ("Rumanía", "Romania"), "EST": ("Estonia", "Estonia"),
    "GRC": ("Grecia", "Greece"), "TUR": ("Turquía", "Turkiye"), "ARE": ("Emiratos Árabes Unidos", "United Arab Emirates"),
    "SAU": ("Arabia Saudí", "Saudi Arabia"), "ISR": ("Israel", "Israel"), "MAR": ("Marruecos", "Morocco"),
    "EGY": ("Egipto", "Egypt"), "NGA": ("Nigeria", "Nigeria"), "KEN": ("Kenia", "Kenya"),
    "ZAF": ("Sudáfrica", "South Africa"), "IND": ("India", "India"), "CHN": ("China", "China"),
    "JPN": ("Japón", "Japan"), "KOR": ("Corea del Sur", "South Korea"), "SGP": ("Singapur", "Singapore"),
    "HKG": ("Hong Kong", "Hong Kong"), "MYS": ("Malasia", "Malaysia"), "THA": ("Tailandia", "Thailand"),
    "VNM": ("Vietnam", "Vietnam"), "IDN": ("Indonesia", "Indonesia"), "PHL": ("Filipinas", "Philippines"),
    "AUS": ("Australia", "Australia"), "NZL": ("Nueva Zelanda", "New Zealand"),
}

# codigo: (clave, nombre es, nombre en, mayor_es_mejor)
INDICATORS = {
    "NY.GDP.PCAP.CD": ("gdp_pc", "PIB por habitante (US$)", "GDP per capita (US$)", True),
    "NY.GDP.MKTP.CD": ("gdp", "PIB total (US$)", "Total GDP (US$)", True),
    "NY.GDP.MKTP.KD.ZG": ("growth", "Crecimiento del PIB (%)", "GDP growth (%)", True),
    "FP.CPI.TOTL.ZG": ("inflation", "Inflación (%)", "Inflation (%)", False),
    "SL.UEM.TOTL.ZS": ("unemployment", "Desempleo (%)", "Unemployment (%)", False),
    "IT.NET.USER.ZS": ("internet", "Usuarios de internet (%)", "Internet users (%)", True),
    "SP.POP.TOTL": ("population", "Población", "Population", True),
    "SP.URB.TOTL.IN.ZS": ("urban", "Población urbana (%)", "Urban population (%)", True),
    "EN.POP.DNST": ("density", "Densidad (hab/km²)", "Density (people/km²)", True),
    "NE.CON.PRVT.PC.KD": ("consumption_pc", "Consumo privado por habitante (US$)", "Private consumption per capita (US$)", True),
    "TM.VAL.FOOD.ZS.UN": ("imp_food", "Importaciones de alimentos (% del total)", "Food imports (% of total)", True),
    "TM.VAL.MANF.ZS.UN": ("imp_manuf", "Importaciones de manufacturas (% del total)", "Manufactured imports (% of total)", True),
    "TM.VAL.FUEL.ZS.UN": ("imp_fuel", "Importaciones de combustibles (% del total)", "Fuel imports (% of total)", True),
    "TM.VAL.ICTG.ZS.UN": ("imp_ict", "Importaciones de tecnología (% del total)", "ICT goods imports (% of total)", True),
    "TX.VAL.MANF.ZS.UN": ("exp_manuf", "Exportaciones de manufacturas (% del total)", "Manufactured exports (% of total)", True),
    "BX.GSR.CCIS.ZS": ("exp_ict_serv", "Exportaciones de servicios digitales (% de servicios)", "ICT service exports (% of services)", True),
    "BM.GSR.CMCP.ZS": ("simp_digital", "Compra de servicios informáticos, comunicaciones y otros (% servicios importados)", "Computer, communications and other services imports (% of service imports)", True),
    "BM.GSR.INSF.ZS": ("simp_fin", "Compra de servicios financieros y seguros (% servicios importados)", "Insurance and financial services imports (% of service imports)", True),
    "BM.GSR.TRAN.ZS": ("simp_transport", "Compra de servicios de transporte (% servicios importados)", "Transport services imports (% of service imports)", True),
    "BM.GSR.TRVL.ZS": ("simp_travel", "Compra de viajes y turismo (% servicios importados)", "Travel services imports (% of service imports)", True),
}

REGIONS = {
    "Norteamérica|North America": ["USA", "CAN", "MEX"],
    "Latinoamérica|Latin America": ["BRA", "ARG", "CHL", "COL", "PER", "URY", "PAN", "CRI", "DOM"],
    "Europa|Europe": ["ESP", "PRT", "FRA", "DEU", "ITA", "NLD", "BEL", "CHE", "AUT", "IRL", "GBR", "SWE", "NOR", "DNK", "FIN", "POL", "CZE", "ROU", "EST", "GRC"],
    "Oriente Medio y África|Middle East & Africa": ["TUR", "ARE", "SAU", "ISR", "MAR", "EGY", "NGA", "KEN", "ZAF"],
    "Asia-Pacífico|Asia-Pacific": ["IND", "CHN", "JPN", "KOR", "SGP", "HKG", "MYS", "THA", "VNM", "IDN", "PHL", "AUS", "NZL"],
}
REGION_OF = {iso: name for name, isos in REGIONS.items() for iso in isos}

# Países añadidos cada día por el motor de crecimiento
try:
    with open(os.path.join(ROOT, "data", "coverage.json"), encoding="utf-8") as _f:
        for _c in json.load(_f).get("added", []):
            if _c["iso"] not in COUNTRIES:
                COUNTRIES[_c["iso"]] = (_c["es"], _c["en"])
                for _name in REGIONS:
                    if _name.startswith(_c["region"] + "|"):
                        REGIONS[_name].append(_c["iso"])
                        REGION_OF[_c["iso"]] = _name
except Exception:
    pass

SERVICE_GROUPS = {
    "simp_digital": ("Servicios digitales, informáticos y profesionales", "Digital, IT and professional services"),
    "simp_fin": ("Servicios financieros y seguros", "Financial and insurance services"),
    "simp_transport": ("Transporte y logística", "Transport and logistics"),
    "simp_travel": ("Viajes y turismo", "Travel and tourism"),
}

# Pesos por sector (suman 1). Transparentes y publicados en la web.
SECTORS = {
    "ecommerce": {"es": "Comercio electrónico", "en": "E-commerce",
                  "w": {"internet": .30, "consumption_pc": .25, "gdp_pc": .15, "urban": .10, "inflation": .10, "growth": .10}},
    "digital": {"es": "Servicios digitales", "en": "Digital services",
                "w": {"internet": .30, "gdp_pc": .20, "exp_ict_serv": .20, "growth": .15, "inflation": .15}},
    "retail": {"es": "Comercio local", "en": "Local retail",
               "w": {"population": .20, "density": .15, "urban": .20, "consumption_pc": .25, "unemployment": .10, "inflation": .10}},
    "automation": {"es": "Automatización", "en": "Automation",
                   "w": {"gdp_pc": .30, "exp_manuf": .25, "internet": .15, "growth": .15, "unemployment": .15}},
    "b2b": {"es": "Servicios B2B", "en": "B2B services",
            "w": {"gdp": .35, "growth": .20, "gdp_pc": .20, "internet": .10, "inflation": .15}},
}

PRODUCT_GROUPS = {
    "imp_food": ("Alimentación y bebidas", "Food and drinks"),
    "imp_manuf": ("Manufacturas (ropa, maquinaria, bienes de consumo)", "Manufactured goods (clothing, machinery, consumer goods)"),
    "imp_fuel": ("Combustibles y energía", "Fuel and energy"),
    "imp_ict": ("Tecnología y electrónica", "Technology and electronics"),
}

API = "https://api.worldbank.org/v2/country/{c}/indicator/{i}?format=json&per_page=1000&date=2016:2026"
IMF = "https://www.imf.org/external/datamapper/api/v1/{i}"
# Fuente alternativa oficial (FMI) si el Banco Mundial no responde: clave -> (codigo FMI, multiplicador)
IMF_FALLBACK = {"gdp_pc": ("NGDPDPC", 1), "gdp": ("NGDPD", 1e9), "growth": ("NGDP_RPCH", 1),
                "inflation": ("PCPIPCH", 1), "unemployment": ("LUR", 1), "population": ("LP", 1e6)}
START = time.time()
BUDGET = 14 * 60  # tiempo maximo para el Banco Mundial (segundos)


def fetch(url, tries=3):
    last = None
    for n in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "PredecirNegocios/1.0"})
            with urllib.request.urlopen(req, timeout=25) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # reintento automatico
            last = e
            time.sleep(3 * (n + 1))
    raise RuntimeError(f"Fallo al descargar {url}: {last}")


def latest_values(code):
    """Devuelve {pais: (valor, año)} con el dato mas reciente disponible."""
    if time.time() - START > BUDGET:
        raise RuntimeError("tiempo agotado")
    url = API.format(c=";".join(COUNTRIES), i=code)
    data = fetch(url)
    out = {}
    if not isinstance(data, list) or len(data) < 2 or not data[1]:
        return out
    pages = int(data[0].get("pages", 1))
    rows = list(data[1])
    for p in range(2, pages + 1):
        more = fetch(url + f"&page={p}")
        if isinstance(more, list) and len(more) > 1 and more[1]:
            rows += more[1]
    for row in rows:
        iso = row.get("countryiso3code")
        val = row.get("value")
        if iso in COUNTRIES and val is not None:
            year = int(row.get("date"))
            if iso not in out or year > out[iso][1]:
                out[iso] = (float(val), year)
    return out


def imf_values(code, mult):
    """Ultimo dato real (año ya cerrado) del FMI DataMapper."""
    this_year = datetime.now(timezone.utc).year
    data = fetch(IMF.format(i=code))
    series = (data.get("values") or {}).get(code) or {}
    out = {}
    for iso in COUNTRIES:
        ys = series.get(iso) or {}
        years = sorted(int(y) for y, v in ys.items() if v is not None and int(y) < this_year)
        if years:
            y = years[-1]
            out[iso] = (float(ys[str(y)]) * mult, y)
    return out


def scale(values, higher_better):
    """Nota 0-100 por posicion (percentil) entre los paises con dato."""
    items = sorted(values.items(), key=lambda kv: kv[1])
    n = len(items)
    res = {}
    for rank, (k, _) in enumerate(items):
        p = 100.0 * rank / (n - 1) if n > 1 else 50.0
        res[k] = round(p if higher_better else 100 - p, 1)
    return res


def main():
    raw, years, errors, src = {}, {}, [], {}
    for code, (key, _, _, _) in INDICATORS.items():
        vals = {}
        try:
            vals = latest_values(code)
            src[key] = "wb"
        except Exception as e:
            errors.append(f"WB {code}: {str(e)[:120]}")
        if len(vals) < 10 and key in IMF_FALLBACK:
            try:
                vals = imf_values(*IMF_FALLBACK[key])
                src[key] = "imf"
            except Exception as e:
                errors.append(f"IMF {key}: {str(e)[:120]}")
        raw[key] = {k: v for k, (v, _) in vals.items()}
        years[key] = {k: y for k, (_, y) in vals.items()}

    have = sum(len(v) for v in raw.values())
    if have < 60:  # proteccion: no sobrescribir con datos pobres
        print("Datos insuficientes, se conserva el archivo anterior.", errors, file=sys.stderr)
        sys.exit(1)

    scores = {key: scale(raw[key], INDICATORS[c][3]) for c, (key, *_rest) in INDICATORS.items() if raw[key]}

    countries = []
    for iso, (es, en) in COUNTRIES.items():
        indic = {}
        for code, (key, les, len_, hb) in INDICATORS.items():
            v = raw[key].get(iso)
            indic[key] = {"value": v, "year": years[key].get(iso), "score": scores.get(key, {}).get(iso),
                          "es": les, "en": len_, "source": (f"https://www.imf.org/external/datamapper/{IMF_FALLBACK[key][0]}@WEO/{iso}"
                                     if src.get(key) == "imf" else f"https://data.worldbank.org/indicator/{code}?locations={iso}")}
        sectors = {}
        for sk, s in SECTORS.items():
            tot, wsum = 0.0, 0.0
            for ik, w in s["w"].items():
                sc = scores.get(ik, {}).get(iso)
                if sc is not None:
                    tot += sc * w
                    wsum += w
            # solo se publica si hay al menos el 50 % del peso con datos reales
            sectors[sk] = round(tot / wsum, 1) if wsum >= 0.5 else None
        valid = [v for v in sectors.values() if v is not None]
        overall = round(sum(valid) / len(valid), 1) if len(valid) >= 3 else None
        # riesgo: inflacion y desempleo altos, crecimiento bajo
        rsk = [100 - scores[k][iso] for k in ("inflation", "unemployment", "growth") if iso in scores.get(k, {})]
        risk = round(sum(rsk) / len(rsk), 1) if len(rsk) >= 2 else None
        products = []
        for pk, (pes, pen) in PRODUCT_GROUPS.items():
            v = raw[pk].get(iso)
            if v is not None:
                products.append({"key": pk, "es": pes, "en": pen, "share": round(v, 1), "year": years[pk].get(iso)})
        products.sort(key=lambda x: -x["share"])
        services = []
        for sk2, (ses, sen) in SERVICE_GROUPS.items():
            v = raw.get(sk2, {}).get(iso)
            if v is not None:
                services.append({"key": sk2, "es": ses, "en": sen, "share": round(v, 1), "year": years[sk2].get(iso)})
        services.sort(key=lambda x: -x["share"])
        reg = REGION_OF.get(iso, "Otros|Other").split("|")
        countries.append({"iso": iso, "es": es, "en": en, "index": overall, "risk": risk, "region_es": reg[0], "region_en": reg[1],
                          "sectors": sectors, "indicators": indic, "imports": products, "services": services})

    ranked = [c for c in countries if c["index"] is not None]
    ranked.sort(key=lambda c: -c["index"])
    for i, c in enumerate(ranked, 1):
        c["rank"] = i

    # Demanda cubierta con importaciones: cuota de importacion alta frente a la media = hueco local
    unmet = []
    for pk, (pes, pen) in PRODUCT_GROUPS.items():
        vals = raw[pk]
        if len(vals) < 5:
            continue
        avg = sum(vals.values()) / len(vals)
        for iso, v in vals.items():
            if v > avg * 1.25:
                unmet.append({"iso": iso, "country_es": COUNTRIES[iso][0], "country_en": COUNTRIES[iso][1],
                              "group_es": pes, "group_en": pen, "share": round(v, 1), "avg": round(avg, 1),
                              "gap": round(v / avg, 2), "year": years[pk].get(iso)})
    unmet.sort(key=lambda x: -x["gap"])

    regions = []
    for name in REGIONS:
        cs = [c for c in ranked if REGION_OF.get(c["iso"]) == name]
        if cs:
            best = max(cs, key=lambda c: c["index"])
            sec_avg = {}
            for sk in SECTORS:
                vals = [c["sectors"][sk] for c in cs if c["sectors"].get(sk) is not None]
                sec_avg[sk] = round(sum(vals) / len(vals), 1) if vals else None
            top_sector = max((k for k in sec_avg if sec_avg[k] is not None), key=lambda k: sec_avg[k], default=None)
            regions.append({"es": name.split("|")[0], "en": name.split("|")[1], "countries": len(cs),
                            "index": round(sum(c["index"] for c in cs) / len(cs), 1),
                            "best_es": best["es"], "best_en": best["en"], "best_index": best["index"],
                            "top_sector": top_sector, "sectors": sec_avg})
    regions.sort(key=lambda r: -r["index"])

    top_ops = []
    for c in ranked:
        for sk, v in c["sectors"].items():
            if v is not None:
                top_ops.append({"iso": c["iso"], "country_es": c["es"], "country_en": c["en"], "sector": sk,
                                "sector_es": SECTORS[sk]["es"], "sector_en": SECTORS[sk]["en"], "score": v})
    top_ops.sort(key=lambda x: -x["score"])

    out = {
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "source": " + ".join(sorted({"World Bank Open Data" if v == "wb" else "IMF DataMapper" for v in src.values()})) or "—",
        "sectors": [{"key": k, "es": s["es"], "en": s["en"], "weights": s["w"]} for k, s in SECTORS.items()],
        "indicators": [{"code": c, "key": k, "es": a, "en": b, "higher_is_better": h} for c, (k, a, b, h) in INDICATORS.items()],
        "countries": countries,
        "top_opportunities": top_ops[:30],
        "unmet_demand": unmet[:40],
        "regions": regions,
        "errors": errors,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    tmp = OUT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, OUT)
    print(f"OK: {len(ranked)} paises con indice, {have} datos oficiales.")


if __name__ == "__main__":
    main()
