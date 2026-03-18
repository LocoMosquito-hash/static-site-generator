import unittest
from split_delimiter import block_to_block_type, blockType


class TestBlockToBlockType(unittest.TestCase):
    """Comprehensive unit tests for block_to_block_type function."""

    # ==================== HEADING TESTS ====================
    def test_heading_h1(self):
        """Test single # heading."""
        block = "# This is a heading"
        self.assertEqual(block_to_block_type(block), blockType.HEADING)

    def test_heading_h2(self):
        """Test ## heading."""
        block = "## This is a heading"
        self.assertEqual(block_to_block_type(block), blockType.HEADING)

    def test_heading_h3(self):
        """Test ### heading."""
        block = "### This is a heading"
        self.assertEqual(block_to_block_type(block), blockType.HEADING)

    def test_heading_h4(self):
        """Test #### heading."""
        block = "#### This is a heading"
        self.assertEqual(block_to_block_type(block), blockType.HEADING)

    def test_heading_h5(self):
        """Test ##### heading."""
        block = "##### This is a heading"
        self.assertEqual(block_to_block_type(block), blockType.HEADING)

    def test_heading_h6(self):
        """Test ###### heading."""
        block = "###### This is a heading"
        self.assertEqual(block_to_block_type(block), blockType.HEADING)

    def test_heading_missing_space(self):
        """Test heading without required space after # is not a heading."""
        block = "#This is not a heading"
        self.assertNotEqual(block_to_block_type(block), blockType.HEADING)

    def test_heading_too_many_hashes(self):
        """Test 7+ hashes is not a valid heading."""
        block = "####### This is not a heading"
        self.assertNotEqual(block_to_block_type(block), blockType.HEADING)

    def test_heading_empty(self):
        """Test heading with just # and space."""
        block = "# "
        self.assertEqual(block_to_block_type(block), blockType.HEADING)

    # ==================== CODE BLOCK TESTS ====================
    def test_code_block_single_line(self):
        """Test code block with single line of code."""
        block = "```\nprint('hello')\n```"
        self.assertEqual(block_to_block_type(block), blockType.CODE)

    def test_code_block_multiple_lines(self):
        """Test code block with multiple lines."""
        block = "```\nvar x = 5;\nvar y = 10;\nreturn x + y;\n```"
        self.assertEqual(block_to_block_type(block), blockType.CODE)

    def test_code_block_with_language(self):
        """Test code block with language specifier."""
        block = "```python\ndef hello():\n    print('world')\n```"
        self.assertEqual(block_to_block_type(block), blockType.CODE)

    def test_code_block_with_language_javascript(self):
        """Test code block with javascript language specifier."""
        block = "```javascript\nconst x = 5;\nconsole.log(x);\n```"
        self.assertEqual(block_to_block_type(block), blockType.CODE)

    def test_code_block_empty(self):
        """Test empty code block."""
        block = "```\n```"
        self.assertEqual(block_to_block_type(block), blockType.CODE)

    def test_code_block_with_backticks_inside(self):
        """Test code block with backticks inside."""
        block = "```\nlet x = `hello ${world}`;\n```"
        self.assertEqual(block_to_block_type(block), blockType.CODE)

    def test_backticks_not_code_block(self):
        """Test single backticks are not a code block."""
        block = "`this is inline code`"
        self.assertNotEqual(block_to_block_type(block), blockType.CODE)

    def test_two_backticks_not_code_block(self):
        """Test two backticks on separate lines are not a code block."""
        block = "``\ncode\n``"
        self.assertNotEqual(block_to_block_type(block), blockType.CODE)

    def test_code_block_missing_end(self):
        """Test code block missing closing backticks."""
        block = "```\ncode without closing"
        self.assertNotEqual(block_to_block_type(block), blockType.CODE)

    # ==================== QUOTE BLOCK TESTS ====================
    def test_quote_single_line(self):
        """Test single line quote block."""
        block = "> This is a quote"
        self.assertEqual(block_to_block_type(block), blockType.QUOTE)

    def test_quote_multiple_lines(self):
        """Test multi-line quote block."""
        block = "> This is a quote\n> That continues here\n> And here"
        self.assertEqual(block_to_block_type(block), blockType.QUOTE)

    def test_quote_no_space_after_gt(self):
        """Test quote block without space after >."""
        block = ">This is a quote"
        self.assertEqual(block_to_block_type(block), blockType.QUOTE)

    def test_quote_with_space_after_gt(self):
        """Test quote block with space after >."""
        block = "> This is a quote"
        self.assertEqual(block_to_block_type(block), blockType.QUOTE)

    def test_quote_mixed_spacing(self):
        """Test quote block with mixed spacing (some lines with space, some without)."""
        block = "> Line with space\n>Line without space"
        self.assertEqual(block_to_block_type(block), blockType.QUOTE)

    def test_quote_missing_gt_line(self):
        """Test quote block with one line missing > is not a quote."""
        block = "> First line\nSecond line missing >\n> Third line"
        self.assertNotEqual(block_to_block_type(block), blockType.QUOTE)

    def test_quote_empty_line(self):
        """Test quote block with empty line (just >)."""
        block = "> Quote line\n>\n> Another line"
        self.assertEqual(block_to_block_type(block), blockType.QUOTE)

    # ==================== UNORDERED LIST TESTS ====================
    def test_unordered_list_single_item(self):
        """Test unordered list with single item."""
        block = "- Item 1"
        self.assertEqual(block_to_block_type(block), blockType.UNORDERED_LIST)

    def test_unordered_list_multiple_items(self):
        """Test unordered list with multiple items."""
        block = "- Item 1\n- Item 2\n- Item 3"
        self.assertEqual(block_to_block_type(block), blockType.UNORDERED_LIST)

    def test_unordered_list_with_complex_items(self):
        """Test unordered list with complex items containing special chars."""
        block = "- Item with **bold** text\n- Item with _italic_ text\n- Item with `code`"
        self.assertEqual(block_to_block_type(block), blockType.UNORDERED_LIST)

    def test_unordered_list_missing_space(self):
        """Test unordered list items without space after - are not valid."""
        block = "-Item 1\n-Item 2"
        self.assertNotEqual(block_to_block_type(block), blockType.UNORDERED_LIST)

    def test_unordered_list_mixed_valid_invalid(self):
        """Test unordered list with one item missing space."""
        block = "- Item 1\n-Item 2\n- Item 3"
        self.assertNotEqual(block_to_block_type(block), blockType.UNORDERED_LIST)

    def test_unordered_list_with_longer_content(self):
        """Test unordered list items with longer content."""
        block = "- This is the first item\n- This is the second item with more text\n- Third item"
        self.assertEqual(block_to_block_type(block), blockType.UNORDERED_LIST)

    def test_dash_alone_not_unordered_list(self):
        """Test that just - without space and content is not valid."""
        block = "- \n- "
        # This should be valid since "- " is technically a list item with empty content
        self.assertEqual(block_to_block_type(block), blockType.UNORDERED_LIST)

    # ==================== ORDERED LIST TESTS ====================
    def test_ordered_list_single_item(self):
        """Test ordered list with single item."""
        block = "1. Item 1"
        self.assertEqual(block_to_block_type(block), blockType.ORDERED_LIST)

    def test_ordered_list_multiple_items(self):
        """Test ordered list with multiple items in sequence."""
        block = "1. Item 1\n2. Item 2\n3. Item 3"
        self.assertEqual(block_to_block_type(block), blockType.ORDERED_LIST)

    def test_ordered_list_many_items(self):
        """Test ordered list with many items."""
        block = "1. First\n2. Second\n3. Third\n4. Fourth\n5. Fifth"
        self.assertEqual(block_to_block_type(block), blockType.ORDERED_LIST)

    def test_ordered_list_double_digits(self):
        """Test ordered list with double-digit numbers."""
        block = "1. Item\n2. Item\n3. Item\n4. Item\n5. Item\n6. Item\n7. Item\n8. Item\n9. Item\n10. Item"
        self.assertEqual(block_to_block_type(block), blockType.ORDERED_LIST)

    def test_ordered_list_missing_space(self):
        """Test ordered list without space after . is not valid."""
        block = "1.Item 1\n2.Item 2"
        self.assertNotEqual(block_to_block_type(block), blockType.ORDERED_LIST)

    def test_ordered_list_wrong_sequence(self):
        """Test ordered list with wrong numbering."""
        block = "1. Item 1\n3. Item 2\n2. Item 3"
        self.assertNotEqual(block_to_block_type(block), blockType.ORDERED_LIST)

    def test_ordered_list_starting_at_wrong_number(self):
        """Test ordered list starting at number other than 1."""
        block = "2. Item 1\n3. Item 2\n4. Item 3"
        self.assertNotEqual(block_to_block_type(block), blockType.ORDERED_LIST)

    def test_ordered_list_skipped_number(self):
        """Test ordered list with skipped number."""
        block = "1. Item 1\n2. Item 2\n4. Item 3"
        self.assertNotEqual(block_to_block_type(block), blockType.ORDERED_LIST)

    def test_ordered_list_with_complex_content(self):
        """Test ordered list with complex content."""
        block = "1. First item with **bold**\n2. Second item with _italic_\n3. Third item with `code`"
        self.assertEqual(block_to_block_type(block), blockType.ORDERED_LIST)

    def test_ordered_list_with_longer_content(self):
        """Test ordered list items with longer content."""
        block = "1. This is the first item in the list\n2. This is the second item with more text\n3. Third item"
        self.assertEqual(block_to_block_type(block), blockType.ORDERED_LIST)

    # ==================== PARAGRAPH TESTS ====================
    def test_paragraph_plain_text(self):
        """Test plain paragraph text."""
        block = "This is just a paragraph of text."
        self.assertEqual(block_to_block_type(block), blockType.PARAGRAPH)

    def test_paragraph_multiline(self):
        """Test multi-line paragraph."""
        block = "This is a paragraph with multiple lines.\nIt continues on the next line.\nAnd here too."
        self.assertEqual(block_to_block_type(block), blockType.PARAGRAPH)

    def test_paragraph_with_markdown_syntax(self):
        """Test paragraph containing markdown syntax."""
        block = "This paragraph has **bold** and _italic_ text but is still a paragraph."
        self.assertEqual(block_to_block_type(block), blockType.PARAGRAPH)

    def test_paragraph_single_word(self):
        """Test single word as paragraph."""
        block = "Hello"
        self.assertEqual(block_to_block_type(block), blockType.PARAGRAPH)

    def test_paragraph_with_special_characters(self):
        """Test paragraph with special characters."""
        block = "This paragraph has special chars: !@#$%^&*()_+-=[]{}|;:,.<>?"
        self.assertEqual(block_to_block_type(block), blockType.PARAGRAPH)

    def test_paragraph_numbers_not_list(self):
        """Test that numbers not formatted as list are paragraph."""
        block = "1 Item 1\n2 Item 2"
        self.assertEqual(block_to_block_type(block), blockType.PARAGRAPH)

    def test_paragraph_hash_not_heading(self):
        """Test that # without space is still a paragraph."""
        block = "#This is not a heading"
        self.assertEqual(block_to_block_type(block), blockType.PARAGRAPH)

    def test_paragraph_dash_not_list(self):
        """Test that dash without space is still a paragraph."""
        block = "-This is not a list"
        self.assertEqual(block_to_block_type(block), blockType.PARAGRAPH)

    # ==================== EDGE CASES ====================
    def test_single_character(self):
        """Test single character block."""
        block = "A"
        self.assertEqual(block_to_block_type(block), blockType.PARAGRAPH)

    def test_block_with_tabs(self):
        """Test block with tabs."""
        block = "This\thas\ttabs"
        self.assertEqual(block_to_block_type(block), blockType.PARAGRAPH)

    def test_block_with_only_spaces(self):
        """Test block containing only spaces (shouldn't happen with strip, but test anyway)."""
        block = "   "
        # This would be a paragraph since it doesn't match any other type
        self.assertEqual(block_to_block_type(block), blockType.PARAGRAPH)

    def test_header_with_multiple_spaces(self):
        """Test header with multiple spaces after #."""
        block = "#   This has multiple spaces after hash"
        self.assertEqual(block_to_block_type(block), blockType.HEADING)

    def test_quote_with_extra_gt_characters(self):
        """Test quote that starts with >>."""
        block = ">> This is a quote"
        self.assertEqual(block_to_block_type(block), blockType.QUOTE)

    def test_ordered_list_with_empty_item(self):
        """Test ordered list with content after number-dot-space."""
        block = "1. \n2. "
        self.assertEqual(block_to_block_type(block), blockType.ORDERED_LIST)


if __name__ == '__main__':
    unittest.main()
