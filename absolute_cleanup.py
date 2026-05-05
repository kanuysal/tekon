import os
import re

def absolute_cleanup_index(filepath):
    print(f"Absolute cleanup for {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Remove ALL instances of homepage_slogan CSS
    content = re.sub(r'\.homepage_slogan.*?\}', '', content, flags=re.DOTALL)
    # Remove any stray media queries for it
    content = re.sub(r'@media.*?\.homepage_slogan.*?\}', '', content, flags=re.DOTALL)
    # Remove body.cssloaded .homepage_slogan blocks
    content = re.sub(r'body\.cssloaded\s+\.homepage_slogan.*?\}', '', content, flags=re.DOTALL)
    
    # 2. Remove ALL instances of homepage_slogan HTML
    content = re.sub(r'<!-- HOMEPAGE SLOGAN.*?</div>\s*</div>', '', content, flags=re.DOTALL)
    content = content.replace('<!-- HOMEPAGE SLOGAN (FIXED) -->', '')
    # Just in case there are multiple
    content = content.replace('<div class="homepage_slogan">', '')
    
    # 3. Inject CLEAN CSS in the head
    clean_css = """
            @font-face {
                font-family: "Prisma";
                src: url("./assets/fonts/Prisma.woff2") format("woff2");
            }

            body {
                opacity: 0;
                background-color: transparent;
            }
            body.menuOpen #shell {
                opacity: 0 !important;
                transition: opacity 0.3s ease-in-out;
            }

            .homepage_slogan {
                position: fixed;
                bottom: 5vh;
                left: 5%;
                width: 90%;
                display: grid;
                grid-template-columns: 1.5fr 1fr;
                align-items: end;
                gap: 2em;
                z-index: 10000;
                pointer-events: none;
                opacity: 0;
                transform: translateY(20px);
                transition: opacity 1.5s 2s, transform 1.5s 2s;
                mix-blend-mode: exclusion !important;
                color: #ffffff !important;
            }
            body.cssloaded .homepage_slogan {
                opacity: 1;
                transform: translateY(0);
            }
            body.capabilities_billboards_open .homepage_slogan,
            body.project_billboards_open .homepage_slogan,
            body.menuOpen .homepage_slogan {
                opacity: 0 !important;
                transition: opacity 0.3s ease-out;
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
            }
            .homepage_slogan .signature {
                font-family: "Prisma", sans-serif;
                font-size: clamp(3rem, 5vw, 5rem);
                text-align: right;
                margin: 0;
            }

            @media (max-width: 768px) {
                .homepage_slogan {
                    grid-template-columns: 1fr;
                    bottom: 2vh;
                    gap: 0.5em;
                }
                .homepage_slogan p, .homepage_slogan .signature {
                    text-align: center;
                }
            }
    """
    
    # Find the style block
    content = re.sub(r'<style>.*?</style>', f'<style>{clean_css}</style>', content, count=1, flags=re.DOTALL)

    # 4. Inject CLEAN HTML at end of body
    slogan_html = """
    <div class="homepage_slogan">
        <p>Ingenieros interdisciplinarios han unido sus fuerzas.<br>Vuestros socios en el reciclaje y empacado textil.</p>
        <div class="signature">INTERLOOMS</div>
    </div>
    """
    if 'homepage_slogan' not in content:
        content = content.replace('</body>', slogan_html + '</body>')

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

absolute_cleanup_index(r'd:\minadesign\elements\black white\index.html')
