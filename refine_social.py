import os

def refine_social_links(filepath):
    print(f"Refining social links in {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Fix Web Link
    content = content.replace('https://www.web.com/interlooms/', 'https://interlooms.com')
    # Fix LinkedIn Link
    content = content.replace('https://www.linkedin.com/interlooms.io/', 'https://www.linkedin.com/in/interlooms/')
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    root_dir = r'd:\minadesign\elements\black white'
    for root, dirs, files in os.walk(root_dir):
        if '_safety_backups' in root: continue
        for file in files:
            if file.endswith('.html'):
                refine_social_links(os.path.join(root, file))

if __name__ == "__main__":
    main()
