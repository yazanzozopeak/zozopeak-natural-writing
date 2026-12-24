import unittest
from audit import compare, inventory

class AuditTests(unittest.TestCase):
    def same(self, a, b):
        self.assertEqual(compare(a, b), ({}, {}))
    def changed(self, a, b):
        self.assertTrue(any(compare(a, b)))
    def test_english(self):
        self.same("We have not checked version 2.1.", "Version 2.1 is untested.")
    def test_arabic(self):
        self.same("السعر ٥٠٪ حتى 8 يناير", "لغاية 8 يناير: ٥٠٪")
    def test_changed_number(self):
        self.changed("20 reports", "21 reports")
    def test_duplicate_number(self):
        self.changed("20 from 20", "20")
    def test_url(self):
        self.same("[Docs](https://example.com/x?a=1#b)", "Visit https://example.com/x?a=1#b.")
    def test_url_query(self):
        self.changed("https://example.com/?a=1", "https://example.com/?a=2")
    def test_balanced_parens(self):
        self.same("[link](https://example.com/wiki/Foo_(bar))", "https://example.com/wiki/Foo_(bar)")
    def test_code(self):
        self.changed("Run `npm run build`.", "Run `npm run dev`.")
    def test_fenced_code(self):
        self.changed("\n```py\nx = 1\n```\n", "\n```py\nx = 2\n```\n")
    def test_indented_fence(self):
        self.changed("  ```py\nx = a\n  ```\n", "  ```py\nx = b\n  ```\n")
    def test_emails(self):
        self.changed("mail example@example.com", "mail other@example.com")
    def test_number_order(self):
        self.same("2026-12-24 and 5", "5, on 2026-12-24")
    def test_semantic_limit(self):
        # This is intentionally a documented blind spot; lexical pass != same meaning.
        self.same("Not available on 2 devices", "Available on 2 devices")
    def test_empty(self):
        self.same("", "")
    def test_signed_value(self):
        self.changed("balance -10", "balance 10")
    def test_no_url_number_overlap(self):
        inv = inventory("https://example.com/?v=123")
        self.assertEqual(sum(inv.values()), 1)

if __name__ == "__main__":
    unittest.main()
