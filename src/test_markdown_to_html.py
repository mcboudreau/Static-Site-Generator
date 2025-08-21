# src/test_markdown_to_html.py
import unittest
from markdown_to_blocks import markdown_to_html_node


class TestMarkdownToHtml(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p>"
            "<p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """```
This is text that _should_ remain
the **same** even with inline stuff
```"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\n"
            "the **same** even with inline stuff\n</code></pre></div>",
        )

    def test_heading_and_list(self):
        md = """

        # Title

        - first **bold**
        - second _it_
        - third `code`

        1. one
        2. two
        3. three
        """
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Title</h1>"
            "<ul><li>first <b>bold</b></li><li>second <i>it</i></li><li>third <code>code</code></li></ul>"
            "<ol><li>one</li><li>two</li><li>three</li></ol></div>",
        )

    def test_quote(self):
        md = """
> quoted **bold**
> and _italic_
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>quoted <b>bold</b>\nand <i>italic</i></blockquote></div>",
        )


    if __name__ == "__main__":
        unittest.main()