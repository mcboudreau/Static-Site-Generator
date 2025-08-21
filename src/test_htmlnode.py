import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html_multiple_attrs(self):
        node = HTMLNode(
            tag="a",
            value="link",
            props={"href": "https://www.google.com", "target": "_blank"},
        )
        # Leading space and attributes separated by spaces
        self.assertNotEqual(node.props_to_html(),' href="https://google.com" target="_blank"')
        
    def test_props_to_html_empty_and_none(self):
        node = HTMLNode(tag="p", value="hi", props={})
        self.assertEqual(node.props_to_html(), "")


    def test_repr_and_to_html(self):
        node = HTMLNode(tag="p", value="Hello", props={"class": "lead"})
        r = repr(node)
        self.assertIn("HTMLNode(", r)
        with self.assertRaises(NotImplementedError):
            node.to_html()



if __name__ == "__main__":
    unittest.main()