import os
from markdown_to_blocks import markdown_to_html_node
from extract_title import extract_title

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r", encoding="utf-8") as f:
        md = f.read()

    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()

    # Convert markdown to HTML string
    content_html = markdown_to_html_node(md).to_html()
    
    # Extract title
    title = extract_title(md)

    # Inject
    page_html = template.replace("{{ Title }}", title).replace("{{ Content }}", content_html)
    page_html = page_html.replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')

    # Ensure destination directory exists
    os.makedirs(os.path.dirname(dest_path) or ".", exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(page_html)

    print(f"✅ Wrote {dest_path}")

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    content = os.path.abspath(dir_path_content)
    dst = os.path.abspath(dest_dir_path)

    os.makedirs(dst, exist_ok=True)

    def _recurse(current):
        for name in os.listdir(current):
            path = os.path.join(current, name)
            if os.path.isdir(path):
                _recurse(path)
            elif os.path.isfile(path) and name.lower().endswith(".md"):
                rel_path = os.path.relpath(path, content)
                rel_no_ext = os.path.splitext(rel_path)[0]
                dst_path = os.path.join(dst, rel_no_ext + ".html")

                os.makedirs(os.path.dirname(dst_path), exist_ok=True)

                generate_page(path, template_path, dst_path, basepath)

    _recurse(content)

