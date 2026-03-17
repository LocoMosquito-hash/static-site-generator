import unittest

from htmlnode import HTMLNode, LeafNode


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode(tag="<a>", props={"href": "https://www.google.com","target": "_blank",})
        node2 = HTMLNode(tag="<a>", props={"href": "https://www.google.com","target": "_blank",})
        self.assertEqual(node, node2)

    def test_diff_tag(self):
        node = HTMLNode(tag="<a>", props={"href": "https://www.google.com","target": "_blank",})
        node2 = HTMLNode(tag="<p>", props={"href": "https://www.google.com","target": "_blank",})
        self.assertNotEqual(node, node2)

    def test_empty_tag(self):
        node = HTMLNode(props={"href": "https://www.google.com","target": "_blank",})
        self.assertIsNone(node.tag)

    def test_leaf_to_html_p(self):
        node = LeafNode(tag="p", value="Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")        

    # Add more tests for different tag types.
    def test_leaf_to_html_a(self):
        node = LeafNode(tag="a", value="Google", props={"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), "<a href=https://www.google.com>Google</a>")
        
    def test_leaf_to_html_no_tag(self):
        node = LeafNode(tag=None, value="Just some text")
        self.assertEqual(node.to_html(), "Just some text")

    def test_leaf_to_html_no_value(self):   
        node = LeafNode(tag="p", value=None)
        with self.assertRaises(ValueError):
            node.to_html()


if __name__ == "__main__":
    unittest.main()