import urllib.request
import re
import json
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

urls = [
    'https://www.balkan.com.tr/textile/page/dta61-guillotine-cutting-with-metal-detector/',
    'https://www.balkan.com.tr/textile/page/dta62-guillotine-cutting/',
    'https://www.balkan.com.tr/textile/page/dt30-mega-pulling-machine/',
    'https://www.balkan.com.tr/textile/page/dt70-dt71-feeding-unit/',
    'https://www.balkan.com.tr/textile/page/dt80-box-room/'
]

res = []
for url in urls:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        html = urllib.request.urlopen(req, context=ctx).read().decode('utf-8')
        
        og_img_match = re.search(r'<meta[^>]+property="og:image"[^>]+content="([^"]+)"', html)
        img_url = og_img_match.group(1) if og_img_match else ''
        
        title_match = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.IGNORECASE)
        title = title_match.group(1).strip() if title_match else url.split('/')[-2].replace('-', ' ').title()
        
        # sometimes tags are like <h1 ...> <span> title </span> </h1>
        title = re.sub(r'<[^>]+>', '', title).strip()
        
        res.append({"url": url, "title": title, "img": img_url})
    except Exception as e:
        print("Failed to fetch", url, e)

with open("balkan_data.json", "w", encoding='utf-8') as f:
    json.dump(res, f)
print("Done")
