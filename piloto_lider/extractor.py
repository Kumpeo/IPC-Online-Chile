"""Lector candidato de Product/JSON-LD. Su presencia en Lider está pendiente."""
from __future__ import annotations

import argparse
import csv
import json
import re
import unicodedata
from datetime import datetime
from decimal import Decimal, InvalidOperation
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


def folded(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", text.casefold())
                   if unicodedata.category(c) != "Mn")


def clp(value: object) -> int | None:
    """Acepta enteros, decimal JSON-LD o miles CLP; rechaza fracciones/ambigüedad."""
    if value is None or isinstance(value, bool):
        return None
    s = str(value).strip().replace("CLP", "").replace("$", "").strip()
    if re.fullmatch(r"\d{1,3}(?:\.\d{3})+", s):
        s = s.replace(".", "")
    elif not re.fullmatch(r"\d+(?:\.\d{1,2})?", s):
        return None
    try:
        n = Decimal(s)
        return int(n) if n > 0 and n == n.to_integral_value() else None
    except InvalidOperation:
        return None


def size(name: str) -> tuple[str, int | None, str | None]:
    # Multipacks explícitos tienen prioridad. No convertir 10 x 1 kg en 1 kg.
    match = re.search(r"(?:(\d+)\s*[x×]\s*)?(\d+(?:[.,]\d+)?)\s*(kg|g|gr)\b",
                      name, re.IGNORECASE)
    if not match:
        return "", None, None
    units = int(match[1] or "1")
    grams = Decimal(match[2].replace(",", ".")) * units
    if match[3].lower() == "kg":
        grams *= 1000
    if grams <= 0 or grams != grams.to_integral_value():
        return match[0], None, None
    return match[0], int(grams), "g"


def rice_candidate(name: str) -> bool:
    text = folded(name)
    excluded = ("harina", "fideo", "pasta", "galleta", "papel", "turron",
                "picado", "colado", "masa de arroz", "bebida", "cereal")
    return bool(re.search(r"\barroz\b", text)) and not any(x in text for x in excluded)


class StructuredHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.blocks: list[str] = []
        self.active = False
        self.buffer: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag == "script":
            self.active = dict(attrs).get("type", "").lower() == "application/ld+json"
            self.buffer = []

    def handle_data(self, data):
        if self.active:
            self.buffer.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.active:
            self.blocks.append("".join(self.buffer))
            self.active = False


def products(node):
    if isinstance(node, list):
        for child in node:
            yield from products(child)
    elif isinstance(node, dict):
        types = node.get("@type", [])
        if isinstance(types, str):
            types = [types]
        if "Product" in types:
            yield node
        else:
            for child in node.values():
                yield from products(child)


def context_valid(context: dict) -> bool:
    return (context.get("comuna") == "La Reina"
            and context.get("modalidad") == "despacho"
            and context.get("location_verified") is True
            and bool(context.get("location_evidence")))


def normalize(product: dict, context: dict) -> dict:
    name = str(product.get("name") or "")
    brand = product.get("brand", "")
    if isinstance(brand, dict):
        brand = brand.get("name", "")
    offers = product.get("offers", {})
    if isinstance(offers, list):
        offer = offers[0] if len(offers) == 1 else {}
    else:
        offer = offers if isinstance(offers, dict) else {}
    offer_type = offer.get("@type")
    single_offer = offer_type == "Offer" or (isinstance(offer_type, list) and "Offer" in offer_type)
    price = clp(offer.get("price")) if single_offer and offer.get("priceCurrency") == "CLP" else None
    pack, content, unit = size(name)
    seller = offer.get("seller", {})
    if isinstance(seller, dict):
        seller = seller.get("name", "")
    sku = str(product.get("sku") or "")
    gtin = next((str(product[k]) for k in ("gtin14", "gtin13", "gtin12", "gtin8", "gtin")
                 if product.get(k) is not None), "")
    availability = str(offer.get("availability") or "")
    issues = []
    if not context_valid(context):
        issues.append("ubicacion_no_verificada")
    if not name or not rice_candidate(name):
        issues.append("fuera_de_arroz_o_nombre_ausente")
    if not sku:
        issues.append("sku_ausente")
    if not isinstance(brand, str) or not brand:
        issues.append("marca_ausente_o_ambigua")
    if price is None:
        issues.append("precio_clp_ausente_o_ambiguo")
    if content is None:
        issues.append("formato_no_identificado")
    issues.append("condiciones_de_precio_y_homologacion_pendientes")
    return {
        "captured_at": context["captured_at"], "source_url": context["source_url"],
        "comuna": context["comuna"], "modalidad": context["modalidad"],
        "ubicacion_verificada": context_valid(context), "sku": sku, "gtin": gtin,
        "url_producto": product.get("url", ""), "marca": brand,
        "descripcion": name, "formato_inferido": pack, "contenido_total": content,
        "unidad": unit, "precio_publicado_clp": price, "precio_normal_clp": None,
        "precio_oferta_universal_clp": None, "vendedor": seller,
        "disponibilidad_publicada": availability,
        "estado_qa": "requiere_revision", "apto_indice": False,
        "alertas": "|".join(issues), "version_parser": "0.1.0-candidato-jsonld",
    }


def extract(html: str, context: dict) -> list[dict]:
    for key in ("captured_at", "source_url", "comuna", "modalidad", "location_verified"):
        if key not in context:
            raise ValueError(f"Falta campo de contexto: {key}")
    stamp = datetime.fromisoformat(context["captured_at"].replace("Z", "+00:00"))
    if stamp.tzinfo is None:
        raise ValueError("captured_at debe incluir zona horaria")
    origin = urlparse(context["source_url"])
    if origin.scheme != "https" or origin.hostname != "super.lider.cl":
        raise ValueError("El piloto admite solo el origen supermercado https://super.lider.cl")
    parser = StructuredHTML()
    parser.feed(html)
    found = []
    for block in parser.blocks:
        # JSON inválido debe fallar visiblemente, no aparentar una captura exitosa.
        found.extend(products(json.loads(block)))
    if not found:
        raise ValueError("Sin Product JSON-LD; adaptador DOM de Lider pendiente de validar")
    rows = [normalize(p, context) for p in found]
    seen = set()
    for row in rows:
        # No deduplicar productos anónimos ni variantes por descripción.
        key = (row["sku"], row["vendedor"], row["url_producto"])
        if row["sku"] and key in seen:
            row["alertas"] += "|identificador_repetido"
        seen.add(key)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", type=Path, required=True)
    parser.add_argument("--context", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        rows = extract(args.html.read_text(encoding="utf-8"),
                       json.loads(args.context.read_text(encoding="utf-8")))
        with args.output.open("x", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    except (ValueError, OSError, TypeError) as error:
        parser.exit(1, f"Piloto detenido: {error}\n")
    print(f"{len(rows)} candidatos escritos; 0 aptos para índice; revisión manual pendiente")


if __name__ == "__main__":
    main()
