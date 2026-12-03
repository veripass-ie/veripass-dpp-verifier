import unittest
import verify_dpp as V


class TestVerifyDPP(unittest.TestCase):
    def test_gtin14_check_digit(self):
        self.assertTrue(V.validate_gtin14("05391234567892"))
        self.assertFalse(V.validate_gtin14("05391234567891"))

    def test_gs1_digital_link_parser(self):
        r = V.validate_gs1_digital_link("https://dpp.veripass.ie/01/05391234567892/10/DEMO-2027")
        self.assertEqual(r, {"gtin": "05391234567892", "batch": "DEMO-2027", "serial": None})
        with self.assertRaises(ValueError):
            V.validate_gs1_digital_link("https://dpp.veripass.ie/01/05391234567892/10/BAD SPACE")

    def test_live_demo_2027_sha256_integrity(self):
        info = V.fetch_and_verify(V.DEMO_URL, expected_sha256=V.DEMO_SHA256)
        self.assertEqual(info["sha256"], V.DEMO_SHA256)
        self.assertTrue(info["canonical_utf8"])
        self.assertEqual(info["gtin"], "05391234567892")
        self.assertEqual(info["batch"], "DEMO-2027")
        self.assertGreaterEqual(info["public_field_count"], 20)


if __name__ == "__main__":
    unittest.main()
