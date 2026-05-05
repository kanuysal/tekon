import os
import re

def final_polish(root_dir):
    # 1. Move Homepage Slogan to Body (Fixed) for perfect Blend Mode
    def fix_home_slogan(filepath):
        print(f"Fixing home slogan: {filepath}")
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove it from where it was
        content = re.sub(r'<!-- HOMEPAGE SLOGAN -->.*?</div>\s*</div>', '', content, flags=re.DOTALL)
        content = content.replace('<!-- HOMEPAGE SLOGAN -->', '')
        
        # New CSS for fixed position
        new_css = """
            .homepage_slogan {
                position: fixed;
                bottom: 4vh;
                left: 50%;
                transform: translateX(-50%) translateY(30px);
                width: 90%;
                max-width: 1200px;
                display: grid;
                grid-template-columns: 1.5fr 1fr;
                align-items: end;
                gap: 2em;
                z-index: 9999;
                pointer-events: none;
                opacity: 0;
                transition: opacity 1.5s 2s, transform 1.5s 2s;
                mix-blend-mode: difference !important;
            }
            body.cssloaded .homepage_slogan {
                opacity: 1;
                transform: translateX(-50%) translateY(0);
            }
            .homepage_slogan p {
                font-family: museo-sans, "Helvetica Neue", Helvetica, sans-serif;
                font-size: clamp(1rem, 1.2vw, 1.4rem);
                font-weight: 300;
                line-height: 1.5em;
                margin: 0;
                text-transform: uppercase;
                letter-spacing: 0.1em;
                text-align: left;
                color: #fff;
                mix-blend-mode: difference;
            }
            .homepage_slogan .signature {
                font-family: "Prisma", sans-serif;
                font-size: clamp(3rem, 5vw, 5rem);
                text-align: right;
                margin: 0;
                color: #fff;
                mix-blend-mode: difference;
            }

            @media (max-width: 768px) {
                .homepage_slogan {
                    grid-template-columns: 1fr;
                    text-align: center;
                    bottom: 2vh;
                    gap: 0.5em;
                }
                .homepage_slogan p, .homepage_slogan .signature {
                    text-align: center;
                }
            }
        """
        # Replace the old CSS block
        content = re.sub(r'\.homepage_slogan \{.*?\}', new_css, content, flags=re.DOTALL)
        
        # Inject the HTML at the end of body
        slogan_html = """
    <!-- HOMEPAGE SLOGAN (FIXED) -->
    <div class="homepage_slogan">
        <p>Ingenieros interdisciplinarios han unido sus fuerzas.<br>Vuestros socios en el reciclaje y empacado textil.</p>
        <div class="signature">INTERLOOMS</div>
    </div>
"""
        if 'homepage_slogan' not in content:
            content = content.replace('</body>', slogan_html + '</body>')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

    # 2. Fix About Page Email Button Centering (Vertical)
    def fix_about_cta(filepath):
        print(f"Fixing About CTA: {filepath}")
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Use a more robust centering method
        content = content.replace('display: inline-flex; align-items: center; justify-content: center;', 
                                'display: grid; place-items: center; align-content: center;')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

    # Walk
    for root, dirs, files in os.walk(root_dir):
        if '_safety_backups' in root: continue
        for file in files:
            path = os.path.join(root, file)
            if os.path.basename(path) == 'index.html' and root == root_dir:
                fix_home_slogan(path)
            if 'about' in path and file.endswith('.html'):
                fix_about_cta(path)

final_polish(r'd:\minadesign\elements\black white')
