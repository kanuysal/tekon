import os
import re

def restore_and_fix(root_dir):
    # 1. Restore Lazy Loading (Crucial for the yellow cover animation)
    def restore_lazy(filepath):
        print(f"Restoring lazy loading: {filepath}")
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Change <img src="..." back to <img class="lazy" data-src="..."
        # but only for images in assets/uploads (the project/fiber images)
        content = re.sub(r'<img src="([^"]*assets/uploads/[^"]+)"', r'<img class="lazy" data-src="\1"', content)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

    # 2. Fix Slogan (Exclusion might be too subtle, try Normal white first)
    def fix_slogan_visibility(filepath):
        print(f"Fixing slogan visibility: {filepath}")
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Ensure body.cssloaded is added at the VERY END of head or top of body
        # In case the DOMContentLoaded is too late
        if 'document.body.classList.add(\'cssloaded\')' not in content:
            content = content.replace('</body>', '<script>document.body.classList.add("cssloaded");</script></body>')

        # Update CSS for slogan: Ensure it's white and visible
        # Remove exclusion if it's causing issues, or use a higher opacity
        content = content.replace('mix-blend-mode: exclusion !important;', 'mix-blend-mode: normal !important;')
        content = content.replace('mix-blend-mode: exclusion;', 'mix-blend-mode: normal;')
        
        # Ensure it has a white color
        content = content.replace('color: #ffffff !important;', 'color: #ffffff !important; opacity: 1 !important;')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

    # Walk
    for root, dirs, files in os.walk(root_dir):
        if '_safety_backups' in root: continue
        for file in files:
            path = os.path.join(root, file)
            if file.endswith('.html'):
                restore_lazy(path)
                if os.path.basename(path) == 'index.html' and root == root_dir:
                    fix_slogan_visibility(path)

restore_and_fix(r'd:\minadesign\elements\black white')
