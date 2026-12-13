"""Normaliza tarjetas capturadas del DOM público con captura_dom.js."""
import argparse
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse
from zoneinfo import ZoneInfo

from .extractor import clp, context_valid, rice_candidate, size


def normalize_cards(cards, context):
    if not isinstance(cards, list) or not 1 <= len(cards) <= 10:
        raise ValueError("Esta prueba admite entre 1 y 10 tarjetas")
    stamp = datetime.fromisoformat(context["captured_at"])
    if stamp.tzinfo is None:
        raise ValueError("Fecha sin zona horaria")
    if urlparse(context["source_url"]).hostname != "super.lider.cl":
        raise ValueError("Origen distinto del supermercado")
    result, seen = [], set()
    for card in cards:
        name = card["descripcion"]
        text = card["texto_tarjeta"]
        current = re.search(r"precio actual\s+\$([\d.]+)", text, re.I)
        previous = re.search(r"Costaba\s+\$([\d.]+)", text, re.I)
        actual = clp(current[1]) if current else None
        before = clp(previous[1]) if previous else None
        code = card["id_fuente"]
        url = urljoin("https://super.lider.cl", card["url_producto"]).split("?")[0]
        pack, grams, unit = size(name)
        container = next((x for x in ("Bolsa", "Doypack", "Caja")
                          if re.search(rf"\b{x}\b", name, re.I)), "")
        notes = ["homologacion_ine_pendiente", "precio_normal_no_determinado",
                 "condiciones_oferta_no_verificadas", "sku_gtin_no_validados"]
        if not context_valid(context):
            notes.append("ubicacion_no_verificada")
        if not rice_candidate(name):
            notes.append("fuera_de_muestra")
        if not code or urlparse(url).path.rsplit("/", 1)[-1] != code:
            notes.append("identificador_inconsistente")
        if code in seen:
            notes.append("identificador_repetido")
        seen.add(code)
        if actual is None:
            notes.append("precio_ausente")
        if before is not None and (actual is None or before < actual):
            notes.append("precio_anterior_inconsistente")
        if not card["marca"] or grams is None:
            notes.append("atributos_incompletos")
        if re.search(r"risotto|champiñon|champinon", name, re.I):
            notes.append("variedad_especial_revisar")
        result.append({
            "fecha_local": stamp.astimezone(ZoneInfo('America/Santiago')).date().isoformat(),
            "timestamp_utc": stamp.astimezone(timezone.utc).isoformat(), "comercio": "Lider supermercado",
            "comuna": context["comuna"], "modalidad": context["modalidad"],
            "ubicacion_verificada": context_valid(context),
            "metodo_ubicacion": context.get("location_verification_method", ""),
            "source_url": context["source_url"], "url_producto": url,
            "codigo_fuente": code, "sku": "", "gtin": "", "marca": card["marca"],
            "descripcion": name, "envase": container, "formato_publicado": pack,
            "contenido_total_g": grams, "precio_actual_clp": actual,
            "precio_anterior_publicado_clp": before, "precio_normal_clp": None,
            "precio_oferta_publicada_clp": actual if before is not None else None,
            "oferta_universal_validada": False,
            "disponibilidad_ui": "agotado" if "agotado" in text.lower()
                                  else "agregar_disponible" if "Agregar" in text else "desconocida",
            "precio_por_kg_calculado": round(actual * 1000 / grams, 2) if actual and grams else None,
            "apto_indice": False, "alertas": "|".join(notes),
            "hash_evidencia": hashlib.sha256(text.encode('utf-8')).hexdigest(),
            "version_parser": "0.2.0-dom-piloto",
        })
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cards", type=Path, required=True)
    p.add_argument("--context", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    try:
        rows = normalize_cards(json.loads(args.cards.read_text(encoding="utf-8")),
                               json.loads(args.context.read_text(encoding="utf-8")))
        with args.output.open("x", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    except (ValueError, KeyError, OSError) as error:
        p.exit(1, f"Piloto detenido: {error}\n")
    print(json.dumps({"filas": len(rows), "identificadores_unicos": len({r['codigo_fuente'] for r in rows}),
                      "rebajas_publicadas": sum(r['precio_anterior_publicado_clp'] is not None for r in rows),
                      "aptos_indice": 0}, ensure_ascii=False))


if __name__ == "__main__":
    main()
