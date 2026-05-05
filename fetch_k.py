import urllib.request
import re
import json

url = 'https://www.kavurlar.com.tr/urunlerimiz/tekstil-balya-presi'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req).read().decode('utf-8')

# Find all blocks looking like a product card.
# The URL has links to the subpages.
# Let's find images inside <a> tags pointing to products.
pattern = r'<a[^>]+href="([^"]+urunlerimiz/tekstil-balya-presi/[^"]+)"[^>]*>.*?<img[^>]+(?:src|data-src)="([^"]+)"[^>]*>.*?</a>'
matches = re.findall(pattern, html, re.IGNORECASE | re.DOTALL)

res = []
for href, src in matches:
    if 'opsiyonlar' not in href:
        res.append({"href": href, "img": src})

with open("kavurlar_imgs.json", "w") as f:
    json.dump(res, f)
print("Done")
