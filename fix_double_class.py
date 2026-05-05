import os

def fix_double_class(filepath):
    print(f"Fixing double class in {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    content = content.replace('class="selected" class="capabilities_link"', 'class="capabilities_link selected"')
    content = content.replace('class="capabilities_link" class="selected"', 'class="capabilities_link selected"')

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

fix_double_class(r'd:\minadesign\elements\black white\balkan.html')
fix_double_class(r'd:\minadesign\elements\black white\kavurlar.html')
