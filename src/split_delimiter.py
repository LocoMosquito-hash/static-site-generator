from textnode import TextNode, TextType
from enum import Enum

class blockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    """Split nodes by a delimiter.

    For simple delimiters (like `*`, `_`, `` ` ``) we expect the delimiter to be
    properly paired (even count) and split the text on each delimiter occurrence.

    For markdown-style delimiters like `[` and `![`, we treat them specially:
    - `[...] (url)` for links
    - `![...] (url)` for images

    The markdown-style parsing supports multiple occurrences in one node.
    """

    new_nodes = []
    for node in old_nodes:
        # Markdown-style delimiters do not require matching counts because the closing
        # delimiter is a different character (']').
        if delimiter not in ("[", "!["):
            if node.text.count(delimiter) % 2 != 0:
                raise ValueError(f"Delimiter {delimiter} is not properly closed in text: {node.text}")

        if delimiter in node.text:
            # Handle markdown-style link/image syntax
            if delimiter in ("[", "!["):
                text = node.text
                i = 0
                while i < len(text):
                    start = text.find(delimiter, i)
                    if start == -1:
                        # Append any remaining text after the last match
                        if i < len(text):
                            new_nodes.append(TextNode(text[i:], node.text_type, node.url))
                        break

                    # When parsing links, skip markdown image syntax (![...]) so images can be handled later.
                    if delimiter == "[" and start > 0 and text[start - 1] == "!":
                        # Treat the '[" as literal when preceded by '!' so that image syntax
                        # (![alt](url)) can be handled in a separate pass.
                        # Append the rest of the string as plain text and stop splitting.
                        new_nodes.append(TextNode(text[i:], node.text_type, node.url))
                        break

                    # Append preceding plain text
                    if start > i:
                        new_nodes.append(TextNode(text[i:start], node.text_type, node.url))

                    open_end = start + len(delimiter)
                    close_bracket = text.find("]", open_end)
                    if close_bracket == -1:
                        raise ValueError(f"Delimiter {delimiter} is not properly closed in text: {node.text}")

                    inner_text = text[open_end:close_bracket]

                    # Expect '(' immediately after ']' and a closing ')'
                    if close_bracket + 1 >= len(text) or text[close_bracket + 1] != "(":
                        raise ValueError(f"Delimiter {delimiter} is not properly closed in text: {node.text}")

                    close_paren = text.find(")", close_bracket + 2)
                    if close_paren == -1:
                        raise ValueError(f"Delimiter {delimiter} is not properly closed in text: {node.text}")

                    url = text[close_bracket + 2 : close_paren]
                    new_nodes.append(TextNode(inner_text, text_type, url=url))

                    i = close_paren + 1
            else:
                # Fallback for simple paired delimiters (like `*`, `_`, "`")
                split_texts = node.text.split(delimiter)
                for j, split_text in enumerate(split_texts):
                    # Even indices are outside delimiters (keep original node type/url).
                    # Odd indices are inside delimiters (use provided text_type).
                    if j % 2 == 0:
                        new_nodes.append(TextNode(split_text, node.text_type, node.url))
                    else:
                        new_nodes.append(TextNode(split_text, text_type))
        else:
            new_nodes.append(node)
    return new_nodes

def extract_markdown_images(text):
    # This function is not used in our current implementation, but it could be useful for future features.
    # It extracts markdown image syntax ![alt text](image_url) from the input text and returns a list of tuples (alt_text, image_url).
    import re
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches

def extract_markdown_links(text):
    # This function is not used in our current implementation, but it could be useful for future features.
    # It extracts markdown link syntax [link text](url) from the input text and returns a list of tuples (link_text, url).
    import re
    pattern = r"\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches

# --- HTML conversion helpers --------------------------------------------------
from htmlnode import ParentNode, LeafNode
from textnode import text_node_to_html_node


def text_to_children(text):
    """Convert a markdown text string into a list of HTMLNode children.

    This applies inline markdown parsing (bold, italic, code, links, images) to the
    provided text and returns a list of HTMLNode objects.
    """
    text_nodes = text_to_textnodes(text)
    # Remove any nodes representing empty text to keep the HTML tree clean.
    text_nodes = [n for n in text_nodes if n.text != ""]
    return [text_node_to_html_node(node) for node in text_nodes]


def markdown_to_html_node(markdown):
    """Convert a full markdown document into a single parent HTMLNode.

    The returned node is a <div> whose children are the HTML representations of
    each markdown block.
    """
    blocks = markdown_to_blocks(markdown)
    if not blocks:
        # Keep an empty parent node to avoid ParentNode requiring children.
        return ParentNode("div", [LeafNode(None, "")])

    children = []
    for block in blocks:
        btype = block_to_block_type(block)

        if btype == blockType.PARAGRAPH:
            children.append(ParentNode("p", text_to_children(block)))
            continue

        if btype == blockType.HEADING:
            # Determine heading level based on leading number of '#'
            first_line = block.split("\n", 1)[0]
            hash_count = len(first_line) - len(first_line.lstrip("#"))
            level = min(max(hash_count, 1), 6)
            text = first_line[hash_count:].lstrip()
            children.append(ParentNode(f"h{level}", text_to_children(text)))
            continue

        if btype == blockType.CODE:
            # Preserve raw code text; do not apply inline parsing.
            # Strip the opening and closing backticks.
            inner = block[3:-3]
            inner = inner.lstrip("\n").rstrip("\n")
            code_node = LeafNode("code", inner)
            children.append(ParentNode("pre", [code_node]))
            continue

        if btype == blockType.QUOTE:
            # Remove leading '>' (and optional space) from each line.
            lines = [line[1:].lstrip() for line in block.split("\n")]
            quote_text = "\n".join(lines)
            children.append(ParentNode("blockquote", text_to_children(quote_text)))
            continue

        if btype == blockType.UNORDERED_LIST:
            items = []
            for line in block.split("\n"):
                # Remove the leading '- ' from each item.
                item_text = line[2:].lstrip()
                items.append(ParentNode("li", text_to_children(item_text)))
            children.append(ParentNode("ul", items))
            continue

        if btype == blockType.ORDERED_LIST:
            items = []
            for line in block.split("\n"):
                # Remove leading 'N. ' from each item.
                dot_index = line.find('.')
                item_text = line[dot_index + 1 :].lstrip()
                items.append(ParentNode("li", text_to_children(item_text)))
            children.append(ParentNode("ol", items))
            continue

        # Fallback to paragraph.
        children.append(ParentNode("p", text_to_children(block)))

    return ParentNode("div", children)


def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text.count("![") > 0:
            split_texts = node.text.split("![")
            for i, split_text in enumerate(split_texts):
                if i == 0:
                    new_nodes.append(TextNode(split_text, node.text_type, node.url))
                else:
                    # Find the closing parenthesis for the image URL
                    closing_paren = split_text.find("]")
                    if closing_paren != -1:
                        alt_text = split_text[:closing_paren]
                        image_url = split_text[closing_paren + 2:-1]  # Exclude the closing parenthesis and the URL parentheses
                        new_nodes.append(TextNode(alt_text, TextType.IMAGE, url=image_url))
                    else:
                        new_nodes.append(TextNode(split_text, node.text_type, node.url))
        else:
            new_nodes.append(node)
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text.count("[") > 0:
            split_texts = node.text.split("[")
            for i, split_text in enumerate(split_texts):
                if i == 0:
                    new_nodes.append(TextNode(split_text, node.text_type, node.url))
                else:
                    # Find the closing parenthesis for the link URL
                    closing_paren = split_text.find("]")
                    if closing_paren != -1:
                        link_text = split_text[:closing_paren]
                        link_url = split_text[closing_paren + 2:-1]  # Exclude the closing parenthesis and the URL parentheses
                        new_nodes.append(TextNode(link_text, TextType.LINK, url=link_url))
                    else:
                        new_nodes.append(TextNode(split_text, node.text_type, node.url))
        else:
            new_nodes.append(node)
    return new_nodes

def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "![", TextType.IMAGE)
    nodes = split_nodes_delimiter(nodes, "[", TextType.LINK)
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "*", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    return nodes

def markdown_to_blocks(markdown):
    blocks = markdown.split('\n\n')
    stripped_blocks = [block.strip() for block in blocks]
    non_empty_blocks = [block for block in stripped_blocks if block]
    return non_empty_blocks


def block_to_block_type(block):
    """
    Determine the type of a markdown block.
    
    Args:
        block (str): A single block of markdown text with leading/trailing whitespace stripped.
        
    Returns:
        blockType: The type of the block (HEADING, CODE, QUOTE, UNORDERED_LIST, ORDERED_LIST, or PARAGRAPH).
    """
    lines = block.split('\n')
    
    # Check for heading (1-6 # followed by space)
    if lines[0].startswith('#'):
        hash_count = 0
        for char in lines[0]:
            if char == '#':
                hash_count += 1
            else:
                break
        if 1 <= hash_count <= 6 and len(lines[0]) > hash_count and lines[0][hash_count] == ' ':
            return blockType.HEADING
    
    # Check for code block (starts and ends with ```)
    if block.startswith('```') and block.endswith('```'):
        # Must have at least opening and closing backticks
        if block.count('```') >= 2:
            return blockType.CODE
    
    # Check for quote block (every line starts with >)
    is_quote = True
    for line in lines:
        if not line.startswith('>'):
            is_quote = False
            break
    if is_quote:
        return blockType.QUOTE
    
    # Check for unordered list (every line starts with - followed by space)
    is_unordered_list = True
    for line in lines:
        if not line.startswith('- '):
            is_unordered_list = False
            break
    if is_unordered_list and len(lines) > 0:
        return blockType.UNORDERED_LIST
    
    # Check for ordered list (every line starts with number, ., space, numbers increment from 1)
    is_ordered_list = True
    for i, line in enumerate(lines):
        # Check if line starts with the expected number followed by . and space
        expected_number = i + 1
        expected_prefix = f"{expected_number}. "
        if not line.startswith(expected_prefix):
            is_ordered_list = False
            break
    if is_ordered_list and len(lines) > 0:
        return blockType.ORDERED_LIST
    
    # Default to paragraph
    return blockType.PARAGRAPH

