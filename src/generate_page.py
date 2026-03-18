from pathlib import Path

from split_delimiter import (
    block_to_block_type,
    blockType,
    markdown_to_blocks,
    markdown_to_html_node,
)

def extract_title(markdown: str) -> str:
    """
    Extract the h1 header from the markdown text.
    
    Args:
        markdown (str): The markdown text to parse.
        
    Returns:
        str: The title text from the first h1 header, stripped of # and whitespace.
        
    Raises:
        ValueError: If no h1 header is found.
    """
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        btype = block_to_block_type(block)
        if btype == blockType.HEADING:
            first_line = block.split("\n", 1)[0]
            hash_count = len(first_line) - len(first_line.lstrip("#"))
            if hash_count == 1:
                text = first_line[hash_count:].strip()
                return text
    raise ValueError("No h1 header found")


def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    markdown = Path(from_path).read_text(encoding="utf-8")
    template = Path(template_path).read_text(encoding="utf-8")

    content_html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)

    full_html = template.replace("{{ Title }}", title).replace("{{ Content }}", content_html)
    if not basepath:
        basepath = "/"
    if not basepath.startswith("/"):
        basepath = f"/{basepath}"
    if not basepath.endswith("/"):
        basepath = f"{basepath}/"
    full_html = full_html.replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')

    dest = Path(dest_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(full_html, encoding="utf-8")


def generate_pages_recursive(dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str) -> None:
    content_dir = Path(dir_path_content)
    dest_dir = Path(dest_dir_path)

    for entry in content_dir.iterdir():
        if entry.is_dir():
            generate_pages_recursive(str(entry), template_path, str(dest_dir / entry.name), basepath)
            continue

        if entry.is_file() and entry.suffix == ".md":
            dest_path = dest_dir / f"{entry.stem}.html"
            generate_page(str(entry), template_path, str(dest_path), basepath)
