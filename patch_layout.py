import json
import re

balkan_items = [
    {"url": "https://www.balkan.com.tr/textile/page/dta61-guillotine-cutting-with-metal-detector/", "title": "Dta61 Guillotine Cutting With Metal Detector", "img": "./assets/img/placeholder.jpg"},
    {"url": "https://www.balkan.com.tr/textile/page/dta62-guillotine-cutting/", "title": "Dta62 Guillotine Cutting", "img": "./assets/img/placeholder.jpg"},
    {"url": "https://www.balkan.com.tr/textile/page/dt30-mega-pulling-machine/", "title": "Dt30 Mega Pulling Machine", "img": "./assets/img/placeholder.jpg"},
    {"url": "https://www.balkan.com.tr/textile/page/dt70-dt71-feeding-unit/", "title": "Dt70 Dt71 Feeding Unit", "img": "./assets/img/placeholder.jpg"},
    {"url": "https://www.balkan.com.tr/textile/page/dt80-box-room/", "title": "Dt80 Box Room", "img": "./assets/img/placeholder.jpg"}
]

with open(r"d:\minadesign\elements\black white\kavurlar_imgs.json", "r", encoding="utf-8") as f:
    kavurlar_items_raw = json.load(f)
    
# Remove duplicate language tr_flat.png, first item of zemin-ustu-tek-kasa was wrong
kavurlar_items_raw.pop(0)

def make_li(items, prefix):
    html = ""
    for idx, item in enumerate(items):
        url = item['href'] if 'href' in item else item['url']
        # use generic placeholder if img is missing
        img = item.get('img') or "./assets/img/placeholder.jpg"
        title = item.get('title') or url.split('/')[-1].replace('-', ' ').title()
        
        proj_id = f"{prefix}-{idx}"
        
        html += f'''        <li>
          <a data-project="{proj_id}" href="{url}">
            <div class="thumb_wrapper">
              <svg class="thumb_circle" version="1.1" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 100 100" >
                <circle cx="50" cy="50" r="50"/>
              </svg>
              <div class="size_wrapper">
                <img class="lazy" data-src="{img}" alt="">
              </div>
            </div>
            <p class="title">{title}</p>
            <svg class="dotted_line" version="1.1" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 10 100">
              <line x1="5" y1="0" x2="5" y2="100" />
            </svg> 
            <div class="plus">
              <svg version="1.1" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" >
                <use xlink:href="#icon-plus" />
              </svg> 
            </div>
          </a>
        </li>\n'''
    return html

balkan_html = f'''<div class="landing_option" id="what_we_do">
      <h1 class="outline_head">BALKAN<br>MACHINES</h1>
      <button class="option_button rounded_button">
        <svg version="1.1" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" >
          <use xlink:href="#icon-arrow" />
        </svg>
        BALKAN
      </button>

      <ul class="billboards" id="capabilities_billboards">
{make_li(balkan_items, "balkan")}
      </ul>
    </div>'''

kav_html = f'''<div class="landing_option" id="what_weve_done">
      <h1 class="outline_head">KAVURLAR<br>MACHINES</h1>
      <button class="option_button rounded_button">
        KAVURLAR
        <svg version="1.1" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" >
          <use xlink:href="#icon-arrow" />
        </svg>
      </button>

      <ul class="billboards" id="project_billboards">
{make_li(kavurlar_items_raw, "kavurlar")}
      </ul>
    </div>'''

with open(r"d:\minadesign\elements\interlooms\recycling\index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace what_we_do
content = re.sub(r'<div class="landing_option" id="what_we_do">.*?</ul>\n\s*</div>', balkan_html, content, flags=re.DOTALL)
# Replace what_weve_done
content = re.sub(r'<div class="landing_option" id="what_weve_done">.*?</ul>\n\s*</div>', kav_html, content, flags=re.DOTALL)

with open(r"d:\minadesign\elements\interlooms\recycling\index.html", "w", encoding="utf-8") as f:
    f.write(content)
print("Updated successfully")
