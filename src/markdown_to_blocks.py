from enum import Enum
import re
from htmlnode import HTMLNode, ParentNode, LeafNode
from textnode import TextNode, TextType, text_node_to_html_node
from splitnodes import text_to_textnodes

def markdown_to_blocks(markdown):
    split = markdown.split("\n\n")
    blocks = []

    for each in split:
        if each.strip() != "":
            blocks.append(each.strip())
    return blocks

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = 'quote'
    UL = "unordered_list"
    OL = "ordered_list"


def block_to_block_type(block):
    if not block:
        return BlockType.PARAGRAPH
    
    lines = block.splitlines()

    if len(lines) >= 2 and lines[0].strip() == "```" and lines[-1].strip() == "```":
        code_lines = lines[1:-1]
    # remove trailing whitespace from each line, if desired:
        code_body = "\n".join(line.rstrip() for line in code_lines)
        return BlockType.CODE
    
    if re.match(r"^#{1,6}\s.*$", block):
        return BlockType.HEADING
        
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE
    
    if all(line.lstrip().startswith("- ") for line in lines):
        return BlockType.UL
    
    ordered = True
    for i, line in enumerate(lines, 1):
        if not line.lstrip().startswith(f"{i}. "):
            ordered = False
            break

    if ordered and len(lines) > 0:
        return BlockType.OL
    
    return BlockType.PARAGRAPH
    
def markdown_to_html_node(markdown):
    unfiltered_blocks = markdown_to_blocks(markdown)
    children = []

    for block in unfiltered_blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.CODE:
            children.append(_render_code(block))
        elif block_type == BlockType.HEADING:
            children.append(_render_heading(block))
        elif block_type == BlockType.QUOTE:
            children.append(_render_quote(block))
        elif block_type == BlockType.UL:
            children.append(_render_unordered_list(block))
        elif block_type == BlockType.OL:
            children.append(_render_ordered_list(block))
        elif block_type == BlockType.PARAGRAPH:
            block = " ".join(line.strip() for line in block.splitlines() if line.strip() != "")
            children.append(_render_paragraph(block))
        else:
            # Fallback to paragraph (shouldn't happen with current enum)
            children.append(_render_paragraph(block))

    return ParentNode("div", children)

def text_to_children(text):
    nodes = text_to_textnodes(text)
    return [text_node_to_html_node(n) for n in nodes]
            
def _render_paragraph(block):
    return ParentNode("p", text_to_children(block))

def _render_heading(block):
    i = 0
    while i < len(block) and block[i] == "#":
        i += 1
    level = max(1, min(6, i))
    text = block[i+1:] if i < len(block) and block[i] == " " else block[i:]
    return ParentNode(f"h{level}", text_to_children(text))

def _render_code(block):
    trimmed = block.strip()
    inner = trimmed[3:-3]
    if inner.startswith("\n"):
        inner = inner[1:]
    code_leaf = LeafNode("code", inner)
    return ParentNode("pre",[code_leaf])

def _strip_prefix(line):
    if line.startswith("> "):
        return line[2:]
    if line.startswith(">"):
        return line[1:]
    return line

def _strip_unordered_prefix(line):
    trimmed = line.lstrip()
    if trimmed.startswith("- "):
        return trimmed[2:]
    return trimmed

def _strip_ordered_prefix(line):
    trimmed = line.lstrip()
    # Find "1. ", "2. ", etc.
    if trimmed and trimmed[0].isdigit():
        num, dot, rest = trimmed.partition(". ")
        if dot:  # ensures there's a ". " after the number
            return rest
    return trimmed

def _render_quote(block):
    lines = block.splitlines()
    content = "\n".join(_strip_prefix(line) for line in lines)
    return ParentNode("blockquote", text_to_children(content))

def _render_unordered_list(block):
    lines = block.splitlines()
    items = []
    for line in lines:
        item_text = _strip_unordered_prefix(line)
        items.append(ParentNode("li", text_to_children(item_text)))
    return ParentNode("ul", items)

def _render_ordered_list(block):
    lines = block.splitlines()
    items = []
    for line in lines:
        item_text = _strip_ordered_prefix(line)
        items.append(ParentNode("li", text_to_children(item_text)))
    return ParentNode("ol", items)
