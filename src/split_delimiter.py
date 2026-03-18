from textnode import TextNode


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text.count(delimiter) % 2 != 0:
            raise ValueError(f"Delimiter {delimiter} is not properly closed in text: {node.text}")

        if delimiter in node.text:
            split_texts = node.text.split(delimiter)
            for i, split_text in enumerate(split_texts):
                # Even indices are outside delimiters (keep original node type/url).
                # Odd indices are inside delimiters (use provided text_type).
                if i % 2 == 0:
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
