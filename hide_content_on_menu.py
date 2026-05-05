import os

def hide_content_on_menu(filepath):
    print(f"Adding menu content hiding CSS to {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if 'body.menuOpen #shell {' in content:
        return

    # Look for </style>
    if '</style>' in content:
        content = content.replace('</style>', '            body.menuOpen #shell { opacity: 0 !important; transition: opacity 0.3s ease-in-out; }\n        </style>')
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    root_dir = r'd:\minadesign\elements\black white'
    for root, dirs, files in os.walk(root_dir):
        if '_safety_backups' in root: continue
        for file in files:
            if file.endswith('.html'):
                hide_content_on_menu(os.path.join(root, file))

if __name__ == "__main__":
    main()
