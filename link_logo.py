import os

def link_logo_to_home(filepath, root_dir):
    print(f"Linking logo in {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Determine relative path to root
    rel_path = os.path.relpath(root_dir, os.path.dirname(filepath))
    if rel_path == '.':
        rel_to_root = './'
    else:
        rel_to_root = rel_path.replace('\\', '/') + '/'

    # Target the h1 inside nav
    # We want to wrap INTERLOOMS with an <a> tag ONLY on subpages
    
    is_home = os.path.basename(filepath) == 'index.html' and os.path.dirname(filepath) == root_dir
    
    if is_home:
        # On home, make sure it's NOT a link (revert if already linked)
        content = content.replace('<h1><a href="./">INTERLOOMS</a></h1>', '<h1>INTERLOOMS</h1>')
        content = content.replace('<h1><a href="/">INTERLOOMS</a></h1>', '<h1>INTERLOOMS</h1>')
    else:
        # On subpages, link it
        # Avoid double linking
        if '<h1><a' not in content:
            content = content.replace('<h1>INTERLOOMS</h1>', f'<h1><a href="{rel_to_root}" style="color: inherit; text-decoration: none;">INTERLOOMS</a></h1>')

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    root_dir = r'd:\minadesign\elements\black white'
    for root, dirs, files in os.walk(root_dir):
        if '_safety_backups' in root: continue
        for file in files:
            if file.endswith('.html'):
                link_logo_to_home(os.path.join(root, file), root_dir)

if __name__ == "__main__":
    main()
