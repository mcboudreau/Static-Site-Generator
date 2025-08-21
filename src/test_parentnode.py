import unittest
from htmlnode import LeafNode, HTMLNode, ParentNode

class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_raises_no_tag(self):
        child_node = LeafNode("span", "child")
        with self.assertRaises(ValueError):
            ParentNode(None, [child_node])

    def test_raises_no_children(self):
        with self.assertRaises(ValueError):
            ParentNode("div", None)

    def test_multiple_children(self):
        parent_node = ParentNode(
            "p",
            [
                LeafNode("b", "bold"),
                LeafNode(None, " text "),
                LeafNode("i", "italic"),
            ],
        )
        self.assertEqual(
            parent_node.to_html(),
            "<p><b>bold</b> text <i>italic</i></p>",
        )

if __name__ == "__main__":
    unittest.main()
