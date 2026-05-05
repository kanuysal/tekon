import os

def fix_metadata(filepath):
    print(f"Fixing metadata in {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Meta title / OG title
    content = content.replace('content="ALL WORK"', 'content="TRABAJOS"')
    content = content.replace('content="ABOUT US"', 'content="NOSOTROS"')
    content = content.replace('content="CAPABILITIES"', 'content="COLABORADORES"')
    
    # Page title tag
    content = content.replace('<title>ALL WORK</title>', '<title>TRABAJOS | INTERLOOMS</title>')
    content = content.replace('<title>ABOUT US</title>', '<title>NOSOTROS | INTERLOOMS</title>')
    content = content.replace('<title>HOME</title>', '<title>INICIO | INTERLOOMS</title>')

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    root_dir = r'd:\minadesign\elements\black white'
    for root, dirs, files in os.walk(root_dir):
        if '_safety_backups' in root: continue
        for file in files:
            if file.endswith('.html'):
                fix_metadata(os.path.join(root, file))

if __name__ == "__main__":
    main()
