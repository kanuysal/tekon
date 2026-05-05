import os
import re

def disable_lazy_loading(filepath):
    print(f"Disabling lazy loading for {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Change class="lazy" and data-src="..." to src="..."
    # Note: keep other classes if present
    # Pattern: <img class="lazy" data-src="..."
    content = re.sub(r'<img class="lazy" data-src="([^"]+)"', r'<img src="\1"', content)
    
    # Also handle <img class="lazy" data-src="..." alt="..."
    # and other variations
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    root_dir = r'd:\minadesign\elements\black white'
    # Only for about and work pages where I added new content
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith('.html'):
                if 'about' in root or 'work' in root:
                    disable_lazy_loading(os.path.join(root, file))
                # Also for index.html billboards
                if file == 'index.html' and root == root_dir:
                    disable_lazy_loading(os.path.join(root, file))

if __name__ == "__main__":
    main()
