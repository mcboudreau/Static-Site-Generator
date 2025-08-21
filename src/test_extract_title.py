import unittest
from extract_title import extract_title

class TestExtractTitle(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_with_whitespace(self):
        md = "   #   Hello World   \nMore text"
        self.assertEqual(extract_title(md), "Hello World")

    def test_multiple_h1_uses_first(self):
        md = "# First\n\n# Second"
        self.assertEqual(extract_title(md), "First")

    def test_no_h1_raises(self):
        md = "## Not an H1\nParagraph"
        with self.assertRaises(ValueError):
            extract_title(md)

if __name__ == "__main__":
    unittest.main()