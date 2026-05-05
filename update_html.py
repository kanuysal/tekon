import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Header OBLIO -> INTERLOOMS
content = content.replace("<h1>OBLIO</h1>", "<h1>INTERLOOMS</h1>")

# 2. Hamburger menu: Capabilities -> Colaboradores, update links, remove others
menu_pattern = re.compile(r'<a\s+href="\./capabilities/websites/index\.html"\s+class="capabilities_link"\s*>CAPABILITIES</a>\s*<ul>.*?</ul>', re.DOTALL)
new_menu = """<a
                href="./balkan.html"
                class="capabilities_link"
                >Colaboradores</a
              >

              <ul>
                <li>
                  <a href="./balkan.html">Balkan Recycling</a>
                </li>

                <li>
                  <a href="./kavurlar.html">Kavurlar Prensa</a>
                </li>
              </ul>"""
content = menu_pattern.sub(new_menu, content)

# 3. WHAT WE DO -> BALKAN RECYCLING
content = content.replace('<h1 class="outline_head">WHAT<br />WE DO</h1>', '<h1 class="outline_head">BALKAN<br />RECYCLING</h1>')
content = content.replace('OUR CAPABILITIES\n            </button>', 'DESCUBRE\n            </button>')

# For the 5 items in capabilities, replace hrefs to ./balkan.html
cap_block = re.search(r'<ul class="billboards" id="capabilities_billboards">.*?</ul>', content, re.DOTALL)
if cap_block:
    cap_html = cap_block.group(0)
    cap_html = re.sub(r'href="\./capabilities/[^"]+"', 'href="./balkan.html"', cap_html)
    content = content[:cap_block.start()] + cap_html + content[cap_block.end():]

# 4. LATEST WORK -> KAVURLAR PRENSA
content = content.replace('<h1 class="outline_head">LATEST<br />WORK</h1>', '<h1 class="outline_head">KAVURLAR<br />PRENSA</h1>')
content = content.replace('FEATURED PROJECTS\n              <svg', 'DESCUBRE\n              <svg')

# For the 6 items in latest work, replace hrefs to ./kavurlar.html
proj_block = re.search(r'<ul class="billboards" id="project_billboards">.*?</ul>', content, re.DOTALL)
if proj_block:
    proj_html = proj_block.group(0)
    proj_html = re.sub(r'href="\./work/[^"]+"', 'href="./kavurlar.html"', proj_html)
    content = content[:proj_block.start()] + proj_html + content[proj_block.end():]

# Also footer: we might have a footer menu. Let's do a generic replace for footer if it exists.
# Wait, let's write to file first.
with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated index.html successfully.")
