import os
import re

def update_reel_link(filepath):
    print(f"Updating reel link in {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Pattern for the reel link
    # We want to replace the href, remove target, and change the text
    pattern = r'<a id="reel_link"[^>]+>.*?<span>.*?</span>'
    
    # Replacement
    new_reel_html = '<a id="reel_link" href="mailto:serkan@interlooms.com">\n    <span>CONSULTAS</span>'
    
    content = re.sub(pattern, new_reel_html, content, flags=re.DOTALL)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    root_dir = r'd:\minadesign\elements\black white'
    for root, dirs, files in os.walk(root_dir):
        if '_safety_backups' in root: continue
        for file in files:
            if file.endswith('.html'):
                update_reel_link(os.path.join(root, file))

if __name__ == "__main__":
    main()
