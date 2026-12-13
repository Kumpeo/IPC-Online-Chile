"""Auditoría de identificadores: una suma de control no confirma un GTIN asignado."""
import argparse
import csv
import json
import re
from pathlib import Path


def gtin_check_digit(body):
    if not isinstance(body, str) or not re.fullmatch(r"[0-9]+", body):
        raise ValueError("Se requiere una cadena de dígitos ASCII")
    total = sum(int(digit) * (3 if index % 2 == 0 else 1)
                for index, digit in enumerate(reversed(body)))
    return str((-total) % 10)


def gtin_structure_valid(code):
    return (isinstance(code, str) and len(code) in (8, 12, 13, 14)
            and re.fullmatch(r"[0-9]+", code) is not None
            and code != "0" * len(code)
            and gtin_check_digit(code[:-1]) == code[-1])


def audit(cards, details):
    by_code = {d["codigo_fuente"]: d for d in details}
    if len(by_code) != len(details):
        raise ValueError("Ficha repetida: no unir evidencias ambiguas")
    if {c["id_fuente"] for c in cards} != set(by_code):
        raise ValueError("Las fichas deben corresponder exactamente a la muestra")
    result = []
    for card in cards:
        code = card["id_fuente"]
        d = by_code[code]
        checksum_ok = gtin_structure_valid(code)
        item = d.get("item_publicado")
        result.append({
            "codigo_fuente": code, "descripcion": card["descripcion"], "marca": card["marca"],
            "url_ficha": d["url_ficha"], "item_interno_publicado": item,
            "estado_identificador_interno": "Item publicado; equivalencia SKU no confirmada" if item
                                             else "Item/SKU no publicado en la ficha observada",
            "sku_validado": "", "gtin_validado": "",
            "longitud_codigo_url": len(code), "digito_verificador_observado": code[-1],
            "digito_verificador_esperado": gtin_check_digit(code[:-1]),
            "estructura_gtin_valida": checksum_ok,
            "estado_gtin_url": "candidato_estructural_sin_identidad_confirmada" if checksum_ok
                                else "no_es_gtin_valido_tal_como_esta",
            "precio_ficha_clp": d["precio_ficha_clp"],
            "precio_anterior_publicado_clp": d["precio_anterior_publicado_clp"],
            "ahorro_publicado_clp": d["ahorro_publicado_clp"],
            "tipo_precio_observado": "rebaja_directa_publicada_sin_condicion_explicita_en_ficha"
                                     if d["rebaja_directa_publicada"] else "precio_actual_sin_rebaja_directa_publicada",
            "oferta_universal_validada": False,
            "precio_normal_validado_clp": None,
            "vigencia_oferta_especifica": "no verificada",
            "beneficio_condicionado_observado": "Tarjeta One: 6% devolución en Pesos Mi Club; excluir del precio principal"
                                               if d["beneficio_condicionado_observado"] else "no observado en esta lectura; no demuestra ausencia",
            "vendedor_lider_publicado": d["vendedor_lider"],
            "comuna_revalidada": False, "apto_indice": False,
            "pendientes": "GTIN/SKU no confirmados; reglas de precio y homologación INE; contexto geográfico no revalidado",
        })
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cards", type=Path, required=True)
    p.add_argument("--details", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    try:
        rows = audit(json.loads(args.cards.read_text(encoding="utf-8")),
                     json.loads(args.details.read_text(encoding="utf-8")))
        with args.output.open("x", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    except (OSError, ValueError, KeyError) as error:
        p.exit(1, f"Auditoría detenida: {error}\n")
    print(json.dumps({"productos": len(rows),
                      "items_publicados": sum(bool(r["item_interno_publicado"]) for r in rows),
                      "codigos_url_checksum_valido": sum(r["estructura_gtin_valida"] for r in rows),
                      "gtin_confirmados": 0, "sku_equivalencia_confirmada": 0,
                      "rebajas_directas_publicadas": sum(r["precio_anterior_publicado_clp"] is not None for r in rows)},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
