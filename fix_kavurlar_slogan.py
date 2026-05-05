import os
import re

def fix_index_kavurlar_and_slogan(filepath):
    print(f"Fixing Kavurlar items and Slogan in {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Fix Kavurlar Items (Turkish names and external links)
    # Item 1: Cukur Tip Pres
    content = re.sub(
        r'<img src="https://www\.kavurlar\.com\.tr/timthumb\.php\?src=uploads/WhatsApp Image 2026-03-02 at 13\.12\.18\.jpg.*?">',
        r'<img class="lazy" data-src="./assets/uploads/projects/kavurlar/horizontal-baling.jpg" alt="">',
        content
    )
    content = content.replace('<p class="title">Cukur Tip Pres</p>', '<p class="title">Prensa tipo pozo</p>')

    # Item 2: Tam Otomatik Elyaf Presi
    content = re.sub(
        r'<img src="https://www\.kavurlar\.com\.tr/timthumb\.php\?src=uploads/WhatsApp Image 2026-03-25 at 14\.42\.21\.jpg.*?">',
        r'<img class="lazy" data-src="./assets/uploads/projects/kavurlar/fiber-baling.jpg" alt="">',
        content
    )
    content = content.replace('<p class="title">Tam Otomatik Elyaf Presi</p>', '<p class="title">Prensa de fibra automática</p>')

    # Item 3: Pamuk Presi
    content = re.sub(
        r'<img src="https://www\.kavurlar\.com\.tr/timthumb\.php\?src=uploads/KAVURLAR -120\.jpg.*?">',
        r'<img class="lazy" data-src="./assets/uploads/projects/kavurlar/double-box.jpg" alt="">',
        content
    )
    content = content.replace('<p class="title">Pamuk Presi</p>', '<p class="title">Prensa de algodón</p>')

    # 2. Fix Slogan Visibility
    # Remove the slogan from where it was (inside section#home)
    content = re.sub(r'<!-- HOMEPAGE SLOGAN \(REPOSITIONED\) -->.*?</div>\s*</div>', '', content, flags=re.DOTALL)
    
    # Update the CSS for slogan
    new_slogan_css = """
            .homepage_slogan {
                position: absolute;
                bottom: 4vh;
                left: 50%;
                transform: translateX(-50%) translateY(0);
                width: 90%;
                max-width: 1200px;
                display: grid;
                grid-template-columns: 1.5fr 1fr;
                align-items: end;
                gap: 2em;
                z-index: 1000;
                pointer-events: none;
                opacity: 0;
                transition: opacity 1.5s 2s, transform 1.5s 2s;
                mix-blend-mode: normal !important;
                color: #fff !important;
            }
            body.cssloaded .homepage_slogan {
                opacity: 1;
            }
            /* Hide when billboards are open */
            body.capabilities_billboards_open .homepage_slogan,
            body.project_billboards_open .homepage_slogan,
            body.menuOpen .homepage_slogan {
                display: none !important;
            }
    """
    content = re.sub(r'\.homepage_slogan \{.*?\}', new_slogan_css, content, flags=re.DOTALL)

    # Re-inject the slogan at the END of section#home
    slogan_html = """
    <!-- HOMEPAGE SLOGAN (FINAL) -->
    <div class="homepage_slogan">
        <p>Ingenieros interdisciplinarios han unido sus fuerzas.<br>Vuestros socios en el reciclaje y empacado textil.</p>
        <div class="signature">INTERLOOMS</div>
    </div>
"""
    # Find the end of section#home
    content = content.replace('<!-- HOMEPAGE SLOGAN (REPOSITIONED) -->', '')
    if 'homepage_slogan' not in content:
        content = content.replace('</section>', slogan_html + '</section>', 1)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

fix_index_kavurlar_and_slogan(r'd:\minadesign\elements\black white\index.html')
