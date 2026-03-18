import unittest

from split_delimiter import markdown_to_html_node
from htmlnode import ParentNode, LeafNode


class TestMarkdownToHtmlNode(unittest.TestCase):
    def test_paragraph(self):
        md = "This is a paragraph"
        node = markdown_to_html_node(md)
        expected = ParentNode("div", [ParentNode("p", [LeafNode(None, "This is a paragraph")])])
        self.assertEqual(node, expected)

    def test_heading_and_inline_formatting(self):
        md = "# Hello *world*"
        node = markdown_to_html_node(md)
        expected = ParentNode(
            "div",
            [
                ParentNode(
                    "h1",
                    [
                        LeafNode(None, "Hello "),
                        LeafNode("b", "world"),
                    ],
                )
            ],
        )
        self.assertEqual(node, expected)

    def test_code_block(self):
        md = "```\nprint('x')\n```"
        node = markdown_to_html_node(md)
        expected = ParentNode(
            "div",
            [ParentNode("pre", [LeafNode("code", "print('x')")])],
        )
        self.assertEqual(node, expected)

    def test_unordered_list(self):
        md = "- one\n- two"
        node = markdown_to_html_node(md)
        expected = ParentNode(
            "div",
            [
                ParentNode(
                    "ul",
                    [
                        ParentNode("li", [LeafNode(None, "one")]),
                        ParentNode("li", [LeafNode(None, "two")]),
                    ],
                )
            ],
        )
        self.assertEqual(node, expected)

    def test_ordered_list(self):
        md = "1. one\n2. two"
        node = markdown_to_html_node(md)
        expected = ParentNode(
            "div",
            [
                ParentNode(
                    "ol",
                    [
                        ParentNode("li", [LeafNode(None, "one")]),
                        ParentNode("li", [LeafNode(None, "two")]),
                    ],
                )
            ],
        )
        self.assertEqual(node, expected)


if __name__ == "__main__":
    unittest.main()
