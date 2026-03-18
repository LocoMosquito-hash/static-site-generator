from textnode import TextNode, TextType
from pathlib import Path
import shutil
import sys
from generate_page import generate_pages_recursive

def copy_static_to_public(src: str, dst: str) -> None:
    src_path = Path(src)
    dst_path = Path(dst)
    
    # Delete all contents of the destination directory
    if dst_path.exists():
        shutil.rmtree(dst_path)
    
    # Ensure the destination directory exists
    dst_path.mkdir(parents=True, exist_ok=True)
    
    def _copy_recursive(current_src: Path, current_dst: Path) -> None:
        for item in current_src.iterdir():
            src_item = current_src / item.name
            dst_item = current_dst / item.name
            
            if src_item.is_dir():
                # Create the directory in destination
                dst_item.mkdir(parents=True, exist_ok=True)
                # Recurse into the subdirectory
                _copy_recursive(src_item, dst_item)
            else:
                # Copy the file
                shutil.copy2(src_item, dst_item)
                print(f"Copied {src_item} to {dst_item}")
    
    # Start the recursive copy
    _copy_recursive(src_path, dst_path)

def main() -> None:
    # dummy_text_node = TextNode("This is some anchor text", TextType.LINK, url="https://www.boot.dev")
    # print(dummy_text_node)
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    copy_static_to_public("static", "docs")
    generate_pages_recursive("content", "template.html", "docs", basepath)


if __name__ == "__main__":
    main()