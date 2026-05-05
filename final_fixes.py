import os
import re

def final_homepage_fix(filepath):
    print(f"Applying final homepage fixes to {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Replace BACK with ATRÁS
    content = content.replace('BACK\n    </button>', 'ATRÁS\n    </button>')
    content = content.replace('>BACK</button>', '>ATRÁS</button>') # Just in case

    # 2. Fix Balkan Billboard Images (they were missing or placeholders)
    balkan_images = [
        "./assets/uploads/projects/balkan/dta61 cutting detector.png",
        "./assets/uploads/projects/balkan/dta62 cutting.png",
        "./assets/uploads/projects/balkan/dt30-2023 Pulling.jpg",
        "./assets/uploads/projects/balkan/dt70 feeding.png",
        "./assets/uploads/projects/balkan/dt80 box.jpg"
    ]
    
    # We'll split the content by <li> to be precise
    parts = content.split('<ul class="billboards" id="capabilities_billboards">')
    if len(parts) > 1:
        ul_content, rest = parts[1].split('</ul>', 1)
        li_items = ul_content.split('<li>')
        new_li_items = [li_items[0]] # The stuff before first <li>
        
        for i, item in enumerate(li_items[1:]):
            if i < len(balkan_images):
                # Replace the data-src
                item = re.sub(r'data-src="[^"]+"', f'data-src="{balkan_images[i]}"', item)
            new_li_items.append(item)
        
        parts[1] = '<li>'.join(new_li_items) + '</ul>' + rest
        content = parts[0] + '<ul class="billboards" id="capabilities_billboards">' + parts[1]

    # 3. Fix Kavurlar Billboard Images
    kavurlar_images = [
        "./assets/uploads/projects/kavurlar/single-box.jpg",
        "./assets/uploads/projects/kavurlar/double-box.jpg",
        "./assets/uploads/projects/kavurlar/horizontal-baling.jpg",
        "./assets/uploads/projects/kavurlar/felt-press.jpg",
        "./assets/uploads/projects/kavurlar/fiber-baling.jpg"
    ]
    
    parts = content.split('<ul class="billboards" id="project_billboards">')
    if len(parts) > 1:
        ul_content, rest = parts[1].split('</ul>', 1)
        li_items = ul_content.split('<li>')
        new_li_items = [li_items[0]]
        
        for i, item in enumerate(li_items[1:]):
            if i < len(kavurlar_images):
                item = re.sub(r'data-src="[^"]+"', f'data-src="{kavurlar_images[i]}"', item)
            new_li_items.append(item)
        
        parts[1] = '<li>'.join(new_li_items) + '</ul>' + rest
        content = parts[0] + '<ul class="billboards" id="project_billboards">' + parts[1]

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def update_about_page(filepath):
    print(f"Updating About page: {filepath}")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    translations = [
        ("ABOUT US", "NOSOTROS"),
        ("INTERLOOMS is a digital studio specializing in the use of technology as a design tool. We combine and apply them in unique and interesting ways for projects ranging from HTML, WebGL, VR, video, and physical installations.", 
         "**INTERLOOMS** es un estudio digital especializado en el uso de la tecnología como herramienta de diseño. Las combinamos y aplicamos de formas únicas e interesantes para proyectos que van desde HTML, WebGL, VR, video e instalaciones físicas."),
        ("OUR FAVORITE PROJECTS ARE THINGS WE'VE NEVER DONE BEFORE", "NUESTROS PROYECTOS FAVORITOS SON COSAS QUE NUNCA HEMOS HECHO ANTES"),
        ("Building and maintaining healthy <strong>relationships</strong> is key to how we work internally and collaborate with our clients. If we’re creatively fulfilling each team member and making life easier for our clients, we’re meeting an important goal at INTERLOOMS.",
         "Construir y mantener **relaciones** saludables es clave para nuestra forma de trabajar internamente y colaborar con nuestros clientes. Si cumplimos creativamente con cada miembro del equipo y facilitamos la vida de nuestros clientes, estamos alcanzando un objetivo importante en INTERLOOMS."),
        ("Our time spent outside of the workplace plays an important part of how we show up as our best selves each and every day. Striking a healthy <strong>work/life balance</strong> helps us build a rewarding environment for everyone to thrive under.",
         "El tiempo que pasamos fuera del lugar de trabajo es una parte importante de cómo nos presentamos como nuestra mejor versión cada día. Lograr un equilibrio saludable entre el **trabajo y la vida** nos ayuda a construir un entorno gratificante para que todos prosperen.")
    ]
    
    for old, new in translations:
        content = content.replace(old, new)
        
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

final_homepage_fix(r'd:\minadesign\elements\black white\index.html')
update_about_page(r'd:\minadesign\elements\black white\about\index.html')
