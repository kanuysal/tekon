import os

def translate_menu(filepath):
    print(f"Translating menu in {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Navigation labels
    content = content.replace('>HOME</a>', '>INICIO</a>')
    content = content.replace('>ALL WORK</a>', '>TRABAJOS</a>')
    content = content.replace('>ABOUT US</a>', '>NOSOTROS</a>')
    
    # Reel link (if present)
    content = content.replace('<span>PLAY REEL</span>', '<span>VER REEL</span>')

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    root_dir = r'd:\minadesign\elements\black white'
    for root, dirs, files in os.walk(root_dir):
        if '_safety_backups' in root: continue
        for file in files:
            if file.endswith('.html'):
                translate_menu(os.path.join(root, file))

if __name__ == "__main__":
    main()
