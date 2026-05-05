import os
import re

def update_favicons(filepath, root_dir):
    print(f"Updating favicons in {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Determine relative path to assets
    rel_path = os.path.relpath(root_dir, os.path.dirname(filepath))
    if rel_path == '.':
        rel_to_assets = './assets/icons/'
    else:
        rel_to_assets = rel_path.replace('\\', '/') + '/assets/icons/'

    # 1. Remove all old icon links
    content = re.sub(r'<link rel="(apple-touch-icon|icon|shortcut icon)"[^>]+>', '', content)
    
    # 2. Inject new favicon.png link
    new_favicon_html = f"""
        <link rel="icon" type="image/png" href="{rel_to_assets}favicon.png" />
        <link rel="apple-touch-icon" href="{rel_to_assets}favicon.png" />"""
    
    # Inject before </head>
    if '<link rel="icon"' not in content:
        content = content.replace('</head>', new_favicon_html + '\n    </head>')

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    root_dir = r'd:\minadesign\elements\black white'
    for root, dirs, files in os.walk(root_dir):
        if '_safety_backups' in root: continue
        for file in files:
            if file.endswith('.html'):
                update_favicons(os.path.join(root, file), root_dir)

if __name__ == "__main__":
    main()
