import unittest
from piloto_lider.dom_cards import normalize_cards


class DOMTests(unittest.TestCase):
    def context(self):
        return {"captured_at": "2026-10-20T23:01:00+00:00",
                "source_url": "https://super.lider.cl/search?q=arroz",
                "comuna": "La Reina", "modalidad": "despacho",
                "location_verified": True, "location_evidence": "synthetic_test"}

    def card(self):
        return {"descripcion": "Arroz Prueba Bolsa 1 kg", "marca": "Prueba",
                "id_fuente": "000TEST", "url_producto": "/ip/arroz/000TEST?from=/search",
                "texto_tarjeta": "precio actual $2.000, Costaba $2.550\n$2.000 x kg\nAgregar"}

    def test_price_roles(self):
        row = normalize_cards([self.card()], self.context())[0]
        self.assertEqual(row["precio_actual_clp"], 2000)
        self.assertEqual(row["precio_anterior_publicado_clp"], 2550)
        self.assertEqual(row["precio_oferta_publicada_clp"], 2000)
        self.assertIsNone(row["precio_normal_clp"])
        self.assertFalse(row["oferta_universal_validada"])

    def test_no_inferred_normal_or_gtin(self):
        card = dict(self.card(), texto_tarjeta="precio actual $1.234\nAgregar")
        row = normalize_cards([card], self.context())[0]
        self.assertEqual(row["codigo_fuente"], "000TEST")
        self.assertEqual(row["gtin"], "")
        self.assertEqual(row["sku"], "")
        self.assertIsNone(row["precio_normal_clp"])
        self.assertIsNone(row["precio_oferta_publicada_clp"])
        self.assertFalse(row["apto_indice"])

    def test_availability(self):
        card = dict(self.card(), texto_tarjeta="precio actual $2.000 Agotado")
        self.assertEqual(normalize_cards([card], self.context())[0]["disponibilidad_ui"], "agotado")

    def test_duplicate_and_id_mismatch(self):
        cards = [self.card(), dict(self.card(), url_producto="/ip/arroz/OTHER")]
        row = normalize_cards(cards, self.context())[1]
        self.assertIn("identificador_inconsistente", row["alertas"])
        self.assertIn("identificador_repetido", row["alertas"])

    def test_sample_limit(self):
        with self.assertRaises(ValueError):
            normalize_cards([self.card()] * 11, self.context())

    def test_missing_current_not_confused_with_unit_price(self):
        row = normalize_cards([dict(self.card(), texto_tarjeta="$2.000 x kg")], self.context())[0]
        self.assertIsNone(row["precio_actual_clp"])


if __name__ == "__main__":
    unittest.main()
