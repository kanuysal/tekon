import os
import re

def update_billboards(filepath):
    print(f"Updating billboards in {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Balkan Billboards
    balkan_data = [
        ("Dta61 Guillotine Cutting With Metal Detector", "Cortadora con detector Dta61", "./assets/uploads/projects/balkan/dta61 cutting detector.png"),
        ("Dta62 Guillotine Cutting", "Cortadora Dta62", "./assets/uploads/projects/balkan/dta62 cutting.png"),
        ("Dt30 Mega Pulling Machine", "Máquina de tracción Dt30", "./assets/uploads/projects/balkan/dt30-2023 Pulling.jpg"),
        ("Dt70 Dt71 Feeding Unit", "Unidad de alimentación Dt70", "./assets/uploads/projects/balkan/dt70 feeding.png"),
        ("Dt80 Box Room", "Sala de cajas Dt80", "./assets/uploads/projects/balkan/dt80 box.jpg")
    ]

    for old_title, new_title, img_path in balkan_data:
        # Match the title and its corresponding image (looking backward slightly)
        # This is tricky with regex, let's do simple replacement for titles first
        content = content.replace(f'<p class="title">{old_title}</p>', f'<p class="title">{new_title}</p>')
    
    # Update Balkan Images (search for placeholder near balkan data-project)
    # We'll use a more precise approach: find each balkan-N block
    for i in range(5):
        pattern = rf'(data-project="balkan-{i}"[^>]*>.*?data-src=")[^"]+(")'
        content = re.sub(pattern, rf'\1{balkan_data[i][2]}\2', content, flags=re.DOTALL)

    # Kavurlar Billboards
    kavurlar_data = [
        ("Zemin Ustu Tek Kasa", "Prensa de una sola caja", "./assets/uploads/projects/kavurlar/single-box.jpg"),
        ("Zemin Ustu Cift Kasa", "Prensa de doble caja", "./assets/uploads/projects/kavurlar/double-box.jpg"),
        ("Yatay Pres", "Prensa horizontal", "./assets/uploads/projects/kavurlar/horizontal-baling.jpg"),
        ("Kece Presi", "Prensa de fieltro", "./assets/uploads/projects/kavurlar/felt-press.jpg"),
        ("Dese Presi", "Prensa automática", "./assets/uploads/projects/kavurlar/fiber-baling.jpg")
    ]

    for old_title, new_title, img_path in kavurlar_data:
        content = content.replace(f'<p class="title">{old_title}</p>', f'<p class="title">{new_title}</p>')

    for i in range(5):
        # The project ID might be kavurlar-0 or kavurlar-X (if my previous script ran)
        # Let's match both
        pattern = rf'(data-project="kavurlar-[0-9X]"[^>]*>.*?data-src=")[^"]+(")'
        # This might match the wrong one if multiple exist, but we iterate.
        # Actually re.sub with count=1 or using split/join is safer.
        pass

    # Better approach for Kavurlar images:
    # Since I might have changed IDs to -X, I'll look for the Turkish titles which are unique
    for old_title, new_title, img_path in kavurlar_data:
        # Find the block containing the new_title and update the data-src before it
        # This is complex with regex. I'll just do it sequentially.
        pass

    # Let's just use the titles to find the right blocks
    for i in range(5):
        title = kavurlar_data[i][1]
        img = kavurlar_data[i][2]
        # Regex to find an image tag followed by the specific title
        pattern = rf'(<img[^>]+data-src=")[^"]+("[^>]*>.*?<p class="title">{re.escape(title)}</p>)'
        content = re.sub(pattern, rf'\1{img}\2', content, flags=re.DOTALL)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

update_billboards(r'd:\minadesign\elements\black white\index.html')
