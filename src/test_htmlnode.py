import unittest

from htmlnode import HTMLNode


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



if __name__ == "__main__":
    unittest.main()