import unittest

from stringutils import capitalize, slugify


class CapitalizeTests(unittest.TestCase):
    def test_lowercase_word(self):
        self.assertEqual(capitalize("hello"), "Hello")

    def test_already_capitalized(self):
        self.assertEqual(capitalize("Hello"), "Hello")

    def test_empty_string(self):
        self.assertEqual(capitalize(""), "")


class SlugifyTests(unittest.TestCase):
    def test_basic_sentence(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_extra_whitespace(self):
        self.assertEqual(slugify("  Spaces  Everywhere  "), "spaces-everywhere")


if __name__ == "__main__":
    unittest.main()
