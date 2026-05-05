import os
import re

def sync_header_perfectly(source_file, target_file):
    print(f"Syncing header perfectly from {source_file} to {target_file}...")
    
    with open(source_file, 'r', encoding='utf-8') as f:
        source_content = f.read()
    
    with open(target_file, 'r', encoding='utf-8') as f:
        target_content = f.read()

    header_pattern = r'<header id="mainHeader">.*?</header>'
    header_match = re.search(header_pattern, source_content, re.DOTALL)
    
    if not header_match:
        print(f"Error: Could not find header in {source_file}")
        return

    new_header = header_match.group(0)

    # Since source is index.html (root), the links are ./ and ./work/ etc.
    # Target is also in root, so links are the same.
    
    # We should handle the "selected" class though.
    # In index.html, HOME is selected.
    # In balkan.html, BALKAN RECYCLING should be selected.
    
    if 'balkan.html' in target_file:
        new_header = new_header.replace('class="selected" href="./"', 'href="./"')
        new_header = new_header.replace('href="./balkan.html"', 'href="./balkan.html" class="selected"')
    if 'kavurlar.html' in target_file:
        new_header = new_header.replace('class="selected" href="./"', 'href="./"')
        new_header = new_header.replace('href="./kavurlar.html"', 'href="./kavurlar.html" class="selected"')

    # Replace in target
    target_content = re.sub(r'<header id="mainHeader">.*?</header>', new_header, target_content, flags=re.DOTALL)

    with open(target_file, 'w', encoding='utf-8') as f:
        f.write(target_content)

def main():
    root_dir = r'd:\minadesign\elements\black white'
    source = os.path.join(root_dir, 'index.html')
    sync_header_perfectly(source, os.path.join(root_dir, 'balkan.html'))
    sync_header_perfectly(source, os.path.join(root_dir, 'kavurlar.html'))

if __name__ == "__main__":
    main()
