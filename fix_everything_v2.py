import os
import re

def fix_everything_v2(root_dir):
    # 1. Fix Social Icons (W and in)
    web_symbol = """
    <symbol id="icon-web" viewBox="0 0 24 24">
        <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="2" fill="none" />
        <text x="50%" y="55%" dominant-baseline="middle" text-anchor="middle" font-family="Arial" font-size="12" font-weight="bold" fill="currentColor">W</text>
    </symbol>
    """
    linkedin_symbol = """
    <symbol id="icon-linkedin" viewBox="0 0 24 24">
        <rect x="2" y="2" width="20" height="20" rx="4" fill="currentColor" />
        <text x="50%" y="55%" dominant-baseline="middle" text-anchor="middle" font-family="Arial" font-size="10" font-weight="bold" fill="#000">in</text>
    </symbol>
    """

    # 2. Fix About Page Layout & CTA Centering
    def fix_about_page(filepath):
        print(f"Refining About page: {filepath}")
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Purge any old about text that might have survived
        # Ensure the section has a clear structure
        # Fix the email button centering
        content = content.replace('justify-content: center;', 'justify-content: center; line-height: 1.2;')
        
        # Add a fix for sections to ensure they are visible
        content = content.replace('<section id="about">', '<section id="about" style="position: relative; z-index: 1; background: transparent;">')

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

    # 3. Fix Homepage Slogan Blend Mode
    def fix_home_blend(filepath):
        print(f"Fixing home blend: {filepath}")
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Ensure no background blocks the blend
        content = content.replace('background-color: #edb735;', 'background-color: transparent;')
        
        # Move the slogan to the top of the shell if needed, or ensure it's on top
        # Actually, difference mode requires the canvas to be behind it.
        # Let's ensure the canvas wrapper is visible
        content = content.replace('z-index: 100;', 'z-index: 1000;')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

    # Global walk
    for root, dirs, files in os.walk(root_dir):
        if '_safety_backups' in root: continue
        for file in files:
            if file.endswith('.html'):
                path = os.path.join(root, file)
                with open(path, 'r', encoding='utf-8') as f:
                    c = f.read()
                
                # Update Symbols
                # Remove any existing icon-web/icon-linkedin first to avoid duplicates
                c = re.sub(r'<symbol id="icon-web".*?</symbol>', '', c, flags=re.DOTALL)
                c = re.sub(r'<symbol id="icon-linkedin".*?</symbol>', '', c, flags=re.DOTALL)
                
                # Inject new symbols after <svg class="symbols" style="display: none">
                c = c.replace('<svg class="symbols" style="display: none">', '<svg class="symbols" style="display: none">\n' + web_symbol + linkedin_symbol)
                
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(c)
                
                if 'about' in path:
                    fix_about_page(path)
                if os.path.basename(path) == 'index.html' and root == root_dir:
                    fix_home_blend(path)

fix_everything_v2(r'd:\minadesign\elements\black white')
