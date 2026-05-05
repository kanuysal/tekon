import os
import re

def update_homepage_links(filepath):
    print(f"Updating homepage links in {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Update Balkan links in billboards
    # Example: <a data-project="balkan-0" href="...">
    content = re.sub(r'<a data-project="balkan-\d" href="[^"]+"', r'<a data-project="balkan-X" href="./balkan.html"', content)
    # The X is a placeholder, I should probably keep the index if I want but user said "hepsi ayni linki verecek"
    # Actually, I can just match the pattern.
    
    # Update Kavurlar links in billboards
    content = re.sub(r'<a data-project="kavurlar-\d" href="[^"]+"', r'<a data-project="kavurlar-X" href="./kavurlar.html"', content)

    # Put back the indices (optional but cleaner)
    # Actually, the regex above replaces the whole index. 
    # Let's do it better.
    
    content = re.sub(r'data-project="(balkan-\d)" href="[^"]+"', r'data-project="\1" href="./balkan.html"', content)
    content = re.sub(r'data-project="(kavurlar-\d)" href="[^"]+"', r'data-project="\1" href="./kavurlar.html"', content)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

update_homepage_links(r'd:\minadesign\elements\black white\index.html')
