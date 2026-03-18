import unittest
from generate_page import extract_title

class TestExtractTitle(unittest.TestCase):
    def test_extract_title_simple(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_extract_title_with_whitespace(self):
        self.assertEqual(extract_title("#   Hello   "), "Hello")

    def test_no_h1_raises_error(self):
        with self.assertRaises(ValueError):
            extract_title("No header")

    def test_h2_not_h1(self):
        with self.assertRaises(ValueError):
            extract_title("## Heading 2")

    def test_multiple_blocks_first_is_h1(self):
        markdown = "# Title\n\nSome paragraph"
        self.assertEqual(extract_title(markdown), "Title")

    def test_h1_after_other_blocks(self):
        markdown = "Some text\n\n# Title"
        self.assertEqual(extract_title(markdown), "Title")

if __name__ == '__main__':
    unittest.main()