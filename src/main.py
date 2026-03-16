from textnode import TextNode, TextType

def main():
    dummy_text_node = TextNode("This is some anchor text", TextType.LINK, url="https://www.boot.dev")
    print(dummy_text_node)



if __name__ == "__main__":
    main()