import os
import re

def re_inject_slogan_fixed(filepath):
    print(f"Re-injecting slogan HTML: {filepath}")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Define the HTML
    slogan_html = """
    <!-- HOMEPAGE SLOGAN (RE-INJECTED) -->
    <div class="homepage_slogan">
        <p>Ingenieros interdisciplinarios han unido sus fuerzas.<br>Vuestros socios en el reciclaje y empacado textil.</p>
        <div class="signature">INTERLOOMS</div>
    </div>
"""
    
    # Check if the HTML DIV is already there (not just the CSS class)
    if '<div class="homepage_slogan">' not in content:
        content = content.replace('</body>', slogan_html + '</body>')
        print("Slogan HTML injected.")
    else:
        print("Slogan HTML already exists.")

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

re_inject_slogan_fixed(r'd:\minadesign\elements\black white\index.html')
