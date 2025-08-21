import unittest
from textnode import TextNode, TextType
from splitnodes import split_nodes_delimiter, split_nodes_image, split_nodes_link, text_to_textnodes


class TestSplitNodes(unittest.TestCase):
    def test_code_backticks(self):
        node = TextNode("This is `code` inline", TextType.TEXT)
        out = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            out,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(" inline", TextType.TEXT),
            ],
        )

    def test_bold_double_asterisk(self):
        node = TextNode("**bold** and not", TextType.TEXT)
        out = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(
            out,
            [
                TextNode("bold", TextType.BOLD),
                TextNode(" and not", TextType.TEXT),
            ],
        )

    def test_italic_underscore(self):
        node = TextNode("pre _mid_ post", TextType.TEXT)
        out = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertEqual(
            out,
            [
                TextNode("pre ", TextType.TEXT),
                TextNode("mid", TextType.ITALIC),
                TextNode(" post", TextType.TEXT),
            ],
        )

    def test_pass_through_non_text_node(self):
        link = TextNode("anchor", TextType.LINK, "https://x.y")
        out = split_nodes_delimiter([link], "`", TextType.CODE)
        self.assertEqual(out, [link])

    def test_multiple_splits_chain(self):
        node = TextNode("**bold** and `code` and _italics_", TextType.TEXT)
        # apply in the order you want to bind
        out = split_nodes_delimiter([node], "`", TextType.CODE)
        out = split_nodes_delimiter(out, "**", TextType.BOLD)
        out = split_nodes_delimiter(out, "_", TextType.ITALIC)

        self.assertEqual(
            out,
            [
                TextNode("bold", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(" and ", TextType.TEXT),
                TextNode("italics", TextType.ITALIC),
            ],
        )

    def test_unmatched_raises(self):
        node = TextNode("this has `one backtick only", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "`", TextType.CODE)

class TestSplitNodes(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "Link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("Link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
            ],
            new_nodes,
        )

    def test_non_text_nodes_untouched(self):
        node = TextNode("alt", TextType.IMAGE, "url")
        self.assertEqual(split_nodes_image([node]), [node])
        node2 = TextNode("alt", TextType.LINK, "url")
        self.assertEqual(split_nodes_link([node2]), [node2])

class TestTextToTextNodes(unittest.TestCase):
    def test_full_example(self):
        text = (
            "This is **text** with an _italic_ word and a `code block` and an "
            "![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        )
        self.assertEqual(
            text_to_textnodes(text),
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
        )

    def test_no_markdown(self):
        text = "plain text only"
        self.assertEqual(
            text_to_textnodes(text),
            [TextNode("plain text only", TextType.TEXT)],
        )

    def test_multiple_formats(self):
        text = "**bold** _it_ `code`"
        self.assertEqual(
            text_to_textnodes(text),
            [
                TextNode("bold", TextType.BOLD),
                TextNode(" ", TextType.TEXT),
                TextNode("it", TextType.ITALIC),
                TextNode(" ", TextType.TEXT),
                TextNode("code", TextType.CODE),
            ],
        )

    def test_images_and_links_only(self):
        text = "![a](https://x/a.png)[t](https://x)"
        self.assertEqual(
            text_to_textnodes(text),
            [
                TextNode("a", TextType.IMAGE, "https://x/a.png"),
                TextNode("t", TextType.LINK, "https://x"),
            ],
        )



if __name__ == "__main__":
    unittest.main()