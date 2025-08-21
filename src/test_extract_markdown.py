import unittest
from extract_markdown import extract_markdown_images, extract_markdown_links
from markdown_to_blocks import markdown_to_blocks

class TestMarkdownExtract(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")],
            matches
        )

    def test_multiple_images(self):
        text = "![a](https://x/a.png) and ![b](https://x/b.jpg)"
        self.assertEqual(
            extract_markdown_images(text),
            [("a", "https://x/a.png"), ("b", "https://x/b.jpg")]
        )

    def test_extract_markdown_links(self):
        text = "See [Boot.dev](https://www.boot.dev) and [YT](https://www.youtube.com/@bootdotdev)"
        self.assertEqual(
            extract_markdown_links(text),
            [("Boot.dev", "https://www.boot.dev"),
             ("YT", "https://www.youtube.com/@bootdotdev")]
        )

    def test_links_ignore_images(self):
        text = "image ![alt](https://x.png) and link [here](https://x)"
        self.assertEqual(
            extract_markdown_links(text),
            [("here", "https://x")]
        )

    def test_no_matches(self):
        self.assertEqual(extract_markdown_images("no images here"), [])
        self.assertEqual(extract_markdown_links("no links here"), [])

    class TestMarkdownToBlocks(unittest.TestCase):
        def test_markdown_to_blocks(self):
            md = """
            This is **bolded** paragraph

    This is another paragraph with _italic_ text and `code` here
    This is the same paragraph on a new line

    - This is a list
    - with items
    """
            blocks = markdown_to_blocks(md)
            self.assertEqual(
                blocks,
                [
                    "This is **bolded** paragraph",
                    "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                    "- This is a list\n- with items",
                ],
            )

        def test_leading_and_trailing_newlines(self):
            md = """

# Heading

Paragraph text

"""
            blocks = markdown_to_blocks(md)
            self.assertEqual(
                blocks,
                ["# Heading", "Paragraph text"],
            )

        def test_multiple_empty_lines(self):
            md = "Line 1\n\n\n\nLine 2"
            blocks = markdown_to_blocks(md)
            self.assertEqual(blocks, ["Line 1", "Line 2"])

if __name__ == "__main__":
    unittest.main()
def test_extract_markdown_images(self):
    matches = extract_markdown_images(
        "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
    )
    self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)