import os
import re

def update_contact_info(filepath):
    print(f"Updating contact info in {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update Email
    content = content.replace('info@interlooms.io', 'serkan@interlooms.com')
    content = content.replace('INFO@INTERLOOMS.IO', 'SERKAN@INTERLOOMS.COM')

    # 2. Update Phone/WhatsApp
    # Pattern for tel link: <a href="tel:+15039646642">503-964-6642</a>
    content = re.sub(r'<a href="tel:[^"]+">[^<]+</a>', '<a href="https://wa.me/90633623632" target="_blank" rel="noopener">CONTACTA POR WHATSAPP</a>', content)

    # 3. Update Address
    # Pattern for address link: <a class="address" href="https://goo.gl/maps/unmtejSKXUZcByky5" rel="noopener" target="_blank">...</a>
    new_address_html = '<a class="address" href="https://www.google.com/maps/search/?api=1&query=C/Santa+Rosa+38,+03802+Alcoy,+Comunidad+Valenciana+ESPAÑA" rel="noopener" target="_blank">C/Santa Rosa 38, 03802 Alcoy<br>Comunidad Valenciana ESPAÑA</a>'
    content = re.sub(r'<a class="address" href="[^"]+" rel="noopener" target="_blank">.*?</a>', new_address_html, content, flags=re.DOTALL)

    # 4. Update Social Icons (Twitter/Instagram -> Web/LinkedIn)
    # We need to replace the symbols and the links
    
    # Links replacement
    content = content.replace('twitter', 'web')
    content = content.replace('https://www.twitter.com/interlooms/', 'https://interlooms.com')
    content = content.replace('#icon-twitter', '#icon-web')
    
    content = content.replace('instagram', 'linkedin')
    content = content.replace('https://www.instagram.com/interlooms.io/', 'https://www.linkedin.com/in/interlooms/')
    content = content.replace('#icon-instagram', '#icon-linkedin')

    # 5. Symbols injection (Web and LinkedIn icons)
    # I'll add these to the symbols block if not already there
    web_symbol = """
    <symbol id="icon-web" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="12" cy="12" r="10"></circle>
        <line x1="2" y1="12" x2="22" y2="12"></line>
        <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path>
    </symbol>
    """
    linkedin_symbol = """
    <symbol id="icon-linkedin" viewBox="0 0 24 24" fill="currentColor">
        <path d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z"/>
    </symbol>
    """
    
    if '<symbol id="icon-web"' not in content:
        content = content.replace('</svg>', web_symbol + linkedin_symbol + '\n        </svg>', 1)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    root_dir = r'd:\minadesign\elements\black white'
    for root, dirs, files in os.walk(root_dir):
        if '_safety_backups' in root: continue
        for file in files:
            if file.endswith('.html'):
                update_contact_info(os.path.join(root, file))

if __name__ == "__main__":
    main()
