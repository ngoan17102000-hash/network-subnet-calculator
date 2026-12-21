import unittest
from subnet import plan


class Subnets(unittest.TestCase):
    def test_normalization(self):
        result = plan("192.0.2.70/26", 28)
        self.assertEqual(result["network"], "192.0.2.64/26")
        self.assertEqual(result["hosts"], 62)
        self.assertEqual(result["preview"][-1], "192.0.2.112/28")
        self.assertEqual(result["broadcast"], "192.0.2.127")

    def test_special_prefixes(self):
        for cidr, count in [("192.0.2.0/31", 2), ("192.0.2.5/32", 1),
                            ("::/127", 2), ("::1/128", 1), ("::/126", 3)]:
            self.assertEqual(plan(cidr)["hosts"], count)
            self.assertIsNone(plan(cidr)["broadcast"])

    def test_bounded_ipv6(self):
        result = plan("::/0", 128, 2)
        self.assertEqual(result["subnet_count"], 2**128)
        self.assertEqual(result["preview"], ["::/128", "::1/128"])

    def test_invalid(self):
        for args in [("::",), ("::/64", 32), ("192.0.2.1/24", 33), ("::/0", 64, 0)]:
            with self.assertRaises(ValueError):
                plan(*args)
