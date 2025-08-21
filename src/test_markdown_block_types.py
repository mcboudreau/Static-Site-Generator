import unittest
from markdown_to_blocks import BlockType, block_to_block_type


class TestBlockToBlockType(unittest.TestCase):
    def test_heading(self):
        self.assertEqual(block_to_block_type("# Heading"), BlockType.HEADING)

    def test_heading_no_space(self):
        self.assertEqual(block_to_block_type("#Heading"), BlockType.PARAGRAPH)

    def test_code_block(self):
        code = "```\nprint('hi')\n```"
        self.assertEqual(block_to_block_type(code), BlockType.CODE)

    def test_quote_block(self):
        quote = "> one\n> two\n> three"
        self.assertEqual(block_to_block_type(quote), BlockType.QUOTE)

    def test_unordered_list(self):
        ul = "- item1\n- item2"
        self.assertEqual(block_to_block_type(ul), BlockType.UL)

    def test_ordered_list(self):
        ol = "1. first\n2. second\n3. third"
        self.assertEqual(block_to_block_type(ol), BlockType.OL)

    def test_ordered_list_invalid(self):
        bad = "1. first\n3. third"
        self.assertEqual(block_to_block_type(bad), BlockType.PARAGRAPH)

    def test_paragraph(self):
        para = "This is a plain paragraph."
        self.assertEqual(block_to_block_type(para), BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()