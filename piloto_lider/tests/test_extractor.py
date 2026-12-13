import json
import unittest

from piloto_lider.extractor import clp, extract, rice_candidate, size


class PilotTests(unittest.TestCase):
    def context(self):
        return {"captured_at": "2026-10-20T12:00:00-03:00",
                "source_url": "https://super.lider.cl/",
                "comuna": "La Reina", "modalidad": "despacho",
                "location_verified": False}

    def product(self):
        # Datos sintéticos; no representan precios o identificadores de Lider.
        return {"@type": "Product", "name": "Arroz prueba Bolsa 1 kg",
                "sku": "001TEST", "gtin13": "0000000000000", "brand": {"name": "Prueba"},
                "offers": {"@type": "Offer", "priceCurrency": "CLP", "price": "1234"}}

    def html(self, data):
        return '<script type="application/ld+json">' + json.dumps(data) + '</script>'

    def test_clp(self):
        for value in (1234, "1234", "$1.234", "1234.00"):
            self.assertEqual(clp(value), 1234)
        for value in (True, "1,234", "1234.50", 0, -10, None, "NaN"):
            self.assertIsNone(clp(value))

    def test_pack(self):
        self.assertEqual(size("Arroz 10 x 1 kg")[1], 10000)
        self.assertEqual(size("Arroz 0,5 kg")[1], 500)
        self.assertIsNone(size("Arroz sin formato")[1])

    def test_category(self):
        self.assertTrue(rice_candidate("Arroz Integral 1 kg"))
        for name in ("Harina de arroz", "Fideo de arroz", "Papel de arroz", "Quinoa"):
            self.assertFalse(rice_candidate(name))

    def test_unverified_location_quarantined(self):
        row = extract(self.html(self.product()), self.context())[0]
        self.assertFalse(row["ubicacion_verificada"])
        self.assertFalse(row["apto_indice"])
        self.assertIn("ubicacion_no_verificada", row["alertas"])

    def test_keep_codes_and_price_semantics(self):
        row = extract(self.html(self.product()), self.context())[0]
        self.assertEqual(row["sku"], "001TEST")
        self.assertEqual(row["gtin"], "0000000000000")
        self.assertEqual(row["precio_publicado_clp"], 1234)
        self.assertIsNone(row["precio_normal_clp"])
        self.assertIsNone(row["precio_oferta_universal_clp"])

    def test_aggregate_offer_is_not_sku_price(self):
        p = self.product()
        p["offers"] = {"@type": "AggregateOffer", "lowPrice": 100, "priceCurrency": "CLP"}
        self.assertIsNone(extract(self.html(p), self.context())[0]["precio_publicado_clp"])

    def test_foreign_currency_rejected(self):
        p = self.product()
        p["offers"]["priceCurrency"] = "USD"
        self.assertIsNone(extract(self.html(p), self.context())[0]["precio_publicado_clp"])

    def test_multiple_sellers_not_combined(self):
        p = self.product()
        p["offers"] = [p["offers"], dict(p["offers"], price=500)]
        self.assertIsNone(extract(self.html(p), self.context())[0]["precio_publicado_clp"])

    def test_no_structured_data_fails(self):
        with self.assertRaises(ValueError):
            extract("<html>Sin productos estructurados</html>", self.context())

    def test_invalid_json_fails(self):
        with self.assertRaises(ValueError):
            extract('<script type="application/ld+json">{</script>', self.context())

    def test_duplicate_flagged(self):
        rows = extract(self.html({"@graph": [self.product(), self.product()]}), self.context())
        self.assertIn("identificador_repetido", rows[1]["alertas"])

    def test_timezone_required(self):
        context = dict(self.context(), captured_at="2026-10-20T12:00:00")
        with self.assertRaises(ValueError):
            extract(self.html(self.product()), context)

    def test_evidence_required_for_location(self):
        context = dict(self.context(), location_verified=True)
        self.assertFalse(extract(self.html(self.product()), context)[0]["ubicacion_verificada"])

    def test_marketplace_not_accepted_as_supermarket(self):
        context = dict(self.context(), source_url="https://kiosco.www.lider.cl/")
        with self.assertRaises(ValueError):
            extract(self.html(self.product()), context)


if __name__ == "__main__":
    unittest.main()
