import os
import re

def sync_top_body(source_file, target_file):
    print(f"Syncing top body (symbols + header) from {source_file} to {target_file}...")
    
    with open(source_file, 'r', encoding='utf-8') as f:
        source_content = f.read()
    
    with open(target_file, 'r', encoding='utf-8') as f:
        target_content = f.read()

    # Pattern to match from <body ...> until </header>
    pattern = r'(<body[^>]*>).*?(<header id="mainHeader">.*?</header>)'
    source_match = re.search(pattern, source_content, re.DOTALL)
    
    if not source_match:
        print(f"Error: Could not find top body pattern in {source_file}")
        return

    source_body_tag = source_match.group(1)
    source_symbols_and_header = source_match.group(0).replace(source_body_tag, "")

    # We should keep the target's body tag if it has specific data-section
    target_body_tag_match = re.search(r'<body[^>]*>', target_content)
    if not target_body_tag_match:
        print(f"Error: Could not find body tag in {target_file}")
        return
    
    target_body_tag = target_body_tag_match.group(0)

    # Reconstruct target content
    # Replace from body tag until </header>
    full_pattern = re.escape(target_body_tag) + r'.*?</header>'
    
    # We need to preserve the specific selected class for Balkan/Kavurlar
    header_to_inject = source_symbols_and_header
    if 'balkan.html' in target_file:
        header_to_inject = header_to_inject.replace('class="selected" href="./"', 'href="./"')
        header_to_inject = header_to_inject.replace('href="./balkan.html"', 'href="./balkan.html" class="selected"')
    if 'kavurlar.html' in target_file:
        header_to_inject = header_to_inject.replace('class="selected" href="./"', 'href="./"')
        header_to_inject = header_to_inject.replace('href="./kavurlar.html"', 'href="./kavurlar.html" class="selected"')

    # Fix the double class issue if it might happen again
    header_to_inject = header_to_inject.replace('class="selected" class="capabilities_link"', 'class="capabilities_link selected"')
    header_to_inject = header_to_inject.replace('class="capabilities_link" class="selected"', 'class="capabilities_link selected"')

    new_content = re.sub(full_pattern, target_body_tag + header_to_inject, target_content, flags=re.DOTALL)

    with open(target_file, 'w', encoding='utf-8') as f:
        f.write(new_content)

def main():
    root_dir = r'd:\minadesign\elements\black white'
    source = os.path.join(root_dir, 'index.html')
    sync_top_body(source, os.path.join(root_dir, 'balkan.html'))
    sync_top_body(source, os.path.join(root_dir, 'kavurlar.html'))

if __name__ == "__main__":
    main()
