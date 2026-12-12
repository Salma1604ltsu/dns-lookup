import unittest
from dns_lookup import lookup


class LookupTests(unittest.TestCase):
    def test_duplicates(self):
        def stub(*args, **kwargs):
            return [(0, 0, 0, "", (ip, 0)) for ip in ("::1", "127.0.0.1", "::1")]
        self.assertEqual(lookup("localhost", stub), ["127.0.0.1", "::1"])

    def test_invalid(self):
        for value in ["", "bad host", "https://example.org"]:
            with self.assertRaises(ValueError):
                lookup(value)
