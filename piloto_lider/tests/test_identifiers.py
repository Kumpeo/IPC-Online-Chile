import unittest
from piloto_lider.identifiers import gtin_check_digit, gtin_structure_valid


class IdentifierTests(unittest.TestCase):
    def test_ean13_known_checksum(self):
        self.assertEqual(gtin_check_digit("400638133393"), "1")
        self.assertTrue(gtin_structure_valid("4006381333931"))

    def test_upc_known_checksum(self):
        self.assertTrue(gtin_structure_valid("036000291452"))

    def test_leading_zero_kept(self):
        self.assertTrue(gtin_structure_valid("04006381333931"))

    def test_invalid_check_digit(self):
        self.assertFalse(gtin_structure_valid("00780261500655"))
        self.assertEqual(gtin_check_digit("0078026150065"), "4")

    def test_sample_candidate_only_mathematics(self):
        self.assertTrue(gtin_structure_valid("00780012017677"))

    def test_malformed_and_zero(self):
        for code in (None, 4006381333931, "123", "00000000000000", "４００６３８１３３３９３１", "400638133393X"):
            self.assertFalse(gtin_structure_valid(code))

    def test_empty_body_rejected(self):
        with self.assertRaises(ValueError):
            gtin_check_digit("")


if __name__ == "__main__":
    unittest.main()
