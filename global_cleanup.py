import os
import re

def global_cleanup_and_localize(root_dir):
    print("Starting global cleanup and localization...")
    
    meta_desc = "INTERLOOMS es una consultoría líder especializada en el reciclaje textil y maquinaria de alta gama. Colaboramos con Balkan Recycling y Kavurlar Prensa para ofrecer soluciones sostenibles e innovadoras en la industria textil global."
    meta_keywords = "INTERLOOMS, reciclaje textil, maquinaria textil, Balkan Recycling, Kavurlar Prensa, fibras recicladas, hilos de algodón, consultoría textil, Alcoy, España"
    
    def process_file(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 1. Update Meta Tags
        content = re.sub(r'<meta name="description" content="[^"]+" />', f'<meta name="description" content="{meta_desc}" />', content)
        content = re.sub(r'<meta property="og:description" content="[^"]+">', f'<meta property="og:description" content="{meta_desc}">', content)
        content = re.sub(r'<meta name="web:description" content="[^"]+">', f'<meta name="web:description" content="{meta_desc}">', content)
        content = re.sub(r'<meta name="keywords" content="[^"]+">', f'<meta name="keywords" content="{meta_keywords}">', content)
        
        # 2. Remove gtag and old scripts
        content = re.sub(r'<script async src="https://www.googletagmanager.com/gtag/js.*?/script>', '', content, flags=re.DOTALL)
        content = re.sub(r'<script>.*?window\.dataLayer = window\.dataLayer.*?gtag\(\'config\'.*?</script>', '', content, flags=re.DOTALL)
        
        # 3. Remove "Oblio" references
        content = content.replace('Oblio', 'INTERLOOMS')
        
        # 4. Remove external links to template author if any (e.g. "Site by ...")
        # Assuming common patterns
        content = re.sub(r'<a[^>]+>Site by.*?</a>', '', content, flags=re.IGNORECASE)

        # 5. Fix About CTA Centering (Inline style update)
        if 'about' in filepath:
            content = content.replace('ENVÍANOS UN CORREO</span>', 'ENVÍANOS UN CORREO</span>')
            # Ensure the link is a flex container with center alignment
            content = re.sub(r'class="send_us_an_email" style="[^"]+"', 
                             'class="send_us_an_email" style="display: flex; align-items: center; justify-content: center; text-align: center; width: 300px; height: 300px; border: 2px solid #fff; border-radius: 50%; text-decoration: none; color: #fff; font-family: museo-sans, sans-serif; font-weight: 700; transition: 0.3s;"', 
                             content)

        # 6. Slogan Visibility Fix (Move to inside #home, bottom-aligned)
        if filepath.endswith('index.html') and 'about' not in filepath:
            # Remove from bottom of body if it was there
            content = re.sub(r'<div class="homepage_slogan">.*?</div>\s*</div>', '', content, flags=re.DOTALL)
            
            # Inject inside section#home at the end
            slogan_html = """
    <!-- HOMEPAGE SLOGAN (REPOSITIONED) -->
    <div class="homepage_slogan" style="position: absolute; bottom: 5vh; left: 5%; width: 90%; display: grid; grid-template-columns: 1.5fr 1fr; align-items: end; gap: 2em; z-index: 1000; pointer-events: none; mix-blend-mode: normal;">
        <p style="font-family: museo-sans, sans-serif; font-size: clamp(1rem, 1.2vw, 1.4rem); font-weight: 300; line-height: 1.5em; margin: 0; text-transform: uppercase; letter-spacing: 0.1em; text-align: left; color: #fff;">Ingenieros interdisciplinarios han unido sus fuerzas.<br>Vuestros socios en el reciclaje y empacado textil.</p>
        <div class="signature" style="font-family: 'Prisma', sans-serif; font-size: clamp(3rem, 5vw, 5rem); text-align: right; margin: 0; color: #fff;">INTERLOOMS</div>
    </div>
"""
            if 'homepage_slogan' not in content:
                content = content.replace('</section>', slogan_html + '</section>', 1)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

    for root, dirs, files in os.walk(root_dir):
        if '_safety_backups' in root: continue
        if '.git' in root: continue
        for file in files:
            if file.endswith('.html'):
                process_file(os.path.join(root, file))

global_cleanup_and_localize(r'd:\minadesign\elements\black white')
