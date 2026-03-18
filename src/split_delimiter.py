from textnode import TextNode, TextType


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
    nodes = split_nodes_delimiter(nodes, "*", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    return nodes

def markdown_to_blocks(markdown):
    blocks = markdown.split('\n\n')
    stripped_blocks = [block.strip() for block in blocks]
    non_empty_blocks = [block for block in stripped_blocks if block]
    return non_empty_blocks
