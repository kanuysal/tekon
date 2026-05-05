import os
import re

def final_metadata_and_slogan(root_dir):
    new_title = "Maquinaria Textil - INTERLOOMS"
    og_image = "./assets/uploads/projects/kavurlar/double-box.jpg"
    
    def process_file(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 1. Update Titles
        content = re.sub(r'<title>.*?</title>', f'<title>{new_title}</title>', content)
        content = re.sub(r'<meta itemprop="name" content="[^"]+" />', f'<meta itemprop="name" content="{new_title}" />', content)
        content = re.sub(r'<meta property="og:site_name" content="[^"]+">', f'<meta property="og:site_name" content="{new_title}">', content)
        content = re.sub(r'<meta property="og:title" content="[^"]+">', f'<meta property="og:title" content="{new_title}">', content)

        # 2. Update OG Image
        # Adjust relative path based on directory
        rel_og_image = og_image
        if 'about' in filepath or 'work' in filepath or 'capabilities' in filepath:
            rel_og_image = "../" + og_image.replace('./', '')
        
        content = re.sub(r'<meta itemprop="image" content="[^"]+" />', f'<meta itemprop="image" content="{rel_og_image}" />', content)
        content = re.sub(r'<meta property="og:image" content="[^"]+" />', f'<meta property="og:image" content="{rel_og_image}" />', content)
        content = re.sub(r'<meta name="web:image" content="[^"]+">', f'<meta name="web:image" content="{rel_og_image}">', content)

        # 3. Inject Slogan HTML ONLY in index.html (root)
        if filepath.endswith('index.html') and 'about' not in filepath and 'work' not in filepath:
            slogan_html = """
    <!-- HOMEPAGE SLOGAN (RE-INJECTED) -->
    <div class="homepage_slogan">
        <p>Ingenieros interdisciplinarios han unido sus fuerzas.<br>Vuestros socios en el reciclaje y empacado textil.</p>
        <div class="signature">INTERLOOMS</div>
    </div>
"""
            if 'homepage_slogan' not in content:
                content = content.replace('</body>', slogan_html + '</body>')

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

    for root, dirs, files in os.walk(root_dir):
        if '_safety_backups' in root: continue
        if '.git' in root: continue
        for file in files:
            if file.endswith('.html'):
                process_file(os.path.join(root, file))

final_metadata_and_slogan(r'd:\minadesign\elements\black white')
