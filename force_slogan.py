import os
import re

def diagnostic_force_slogan(filepath):
    print(f"Force-revealing slogan for diagnostic: {filepath}")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Purge all CSS related to homepage_slogan
    content = re.sub(r'\.homepage_slogan.*?\}', '', content, flags=re.DOTALL)
    content = re.sub(r'body\.cssloaded\s+\.homepage_slogan.*?\}', '', content, flags=re.DOTALL)
    content = re.sub(r'/\* Hide when billboards are open \*/.*?\}', '', content, flags=re.DOTALL)
    content = re.sub(r'body\.capabilities_billboards_open.*?\}', '', content, flags=re.DOTALL)
    content = re.sub(r'body\.project_billboards_open.*?\}', '', content, flags=re.DOTALL)
    content = re.sub(r'body\.menuOpen\s+\.homepage_slogan.*?\}', '', content, flags=re.DOTALL)
    
    # 2. Inject forced CSS
    forced_css = """
            .homepage_slogan {
                position: fixed !important;
                bottom: 5vh !important;
                left: 50% !important;
                transform: translateX(-50%) !important;
                width: 90% !important;
                max-width: 1200px !important;
                display: grid !important;
                grid-template-columns: 1.5fr 1fr !important;
                align-items: end !important;
                gap: 2em !important;
                z-index: 999999 !important;
                pointer-events: none !important;
                opacity: 1 !important;
                color: #ffffff !important;
                mix-blend-mode: normal !important;
                visibility: visible !important;
            }
            .homepage_slogan p {
                font-family: museo-sans, sans-serif !important;
                font-size: clamp(1rem, 1.2vw, 1.4rem) !important;
                font-weight: 300 !important;
                line-height: 1.5em !important;
                margin: 0 !important;
                text-transform: uppercase !important;
                letter-spacing: 0.1em !important;
                text-align: left !important;
                color: #ffffff !important;
                opacity: 1 !important;
                visibility: visible !important;
            }
            .homepage_slogan .signature {
                font-family: "Prisma", sans-serif !important;
                font-size: clamp(3rem, 5vw, 5rem) !important;
                text-align: right !important;
                margin: 0 !important;
                color: #ffffff !important;
                opacity: 1 !important;
                visibility: visible !important;
            }
            @media (max-width: 768px) {
                .homepage_slogan {
                    grid-template-columns: 1fr !important;
                }
                .homepage_slogan p, .homepage_slogan .signature {
                    text-align: center !important;
                }
            }
    """
    
    # Find style block and replace content
    content = re.sub(r'<style>.*?</style>', f'<style>{forced_css}</style>', content, count=1, flags=re.DOTALL)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

diagnostic_force_slogan(r'd:\minadesign\elements\black white\index.html')
