import unittest
from normalizer import normalize_uz_phone, parse_soliq_qr, to_latin


class TestUzDataNorm(unittest.TestCase):
    def test_phone_normalization(self):
        self.assertEqual(normalize_uz_phone("90 123-45-67"), "+998901234567")
        self.assertEqual(normalize_uz_phone("+998 (77) 555 01 99"), "+998775550199")
        self.assertEqual(normalize_uz_phone("998201112233"), "+998201112233")

    def test_invalid_phone(self):
        with self.assertRaises(ValueError):
            normalize_uz_phone("12 345 67 89")
        with self.assertRaises(ValueError):
            normalize_uz_phone("90123")

    def test_transliteration(self):
        self.assertEqual(to_latin("Тошкент шаҳри"), "Toshkent shahri")
        self.assertEqual(to_latin("Қўқон ва Ғиждувон"), "Qo'qon va G'ijduvon")

    def test_soliq_qr_parser(self):
        url = "https://ofd.soliq.uz/epi?t=301234567&r=1452&c=20261115143022&s=884920194821"
        data = parse_soliq_qr(url)
        self.assertEqual(data["tin"], "301234567")
        self.assertEqual(data["receipt_number"], "1452")
        self.assertEqual(data["fiscal_sign"], "884920194821")


if __name__ == "__main__":
    unittest.main()
