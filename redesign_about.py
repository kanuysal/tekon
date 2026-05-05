import os
import re

def redesign_about_page(filepath):
    print(f"Redesigning About page: {filepath}")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update Title
    content = content.replace('<h1 class="outline_head">NOSOTROS</h1>', '<h1 class="outline_head">INTERLOOMS</h1>')
    content = content.replace('<h1 class="outline_head">ABOUT US</h1>', '<h1 class="outline_head">INTERLOOMS</h1>')

    # 2. Define the new Spanish content
    intro_desc = "Innovando Textiles con Propósito"
    approach_text = "Somos un equipo apasionado de expertos textiles y diseñadores de moda, liderado por un ingeniero textil con doctorado (Ph.D.) y más de 14 años de experiencia en la industria. Desde hilos de algodón reciclado y tejidos de primera calidad hasta vestidos de novia personalizados, combinamos la innovación científica con el diseño de alta gama. Ya sea que busque materiales sostenibles o consultoría de moda, ofrecemos soluciones globales con un toque personal."
    
    mission_text = "Liderar la industria textil hacia un futuro más sostenible y de alta calidad, combinando el conocimiento científico con la visión artística."
    vision_text = "Un mundo donde los materiales reciclados y el diseño innovador creen belleza sin compromisos."
    
    who_we_are = "Con una profunda pasión por los textiles y la sostenibilidad, nuestra consultoría aporta más de 14 años de experiencia práctica en el reciclaje textil, la innovación de fibras y la producción de telas premium. Fundado por un ingeniero textil con Ph.D., nuestro equipo de cuatro personas incluye expertos en diseño de moda que no solo son creativos, sino también técnicamente capacitados en cada paso del proceso textil."
    
    specialties = [
        "Telas no tejidas en una amplia gama",
        "Pañales y productos sanitarios (incluso para marcas blancas)",
        "Fibras e hilos de algodón reciclado",
        "Telas tejidas de calidad premium",
        "Producción de vestidos de novia y trajes de boda",
        "Consultoría en abastecimiento y fabricación textil",
        "Comercio internacional y logística"
    ]
    specialties_html = "".join([f"<li>{s}</li>" for s in specialties])

    # 3. Construct the new body content
    new_body = f"""
    <div class="module text_module header_module no_client">
      <h1 class="outline_head">INTERLOOMS</h1>
      <p style="font-size: 1.5em; color: #f5b331; font-weight: 900; margin-top: 1em;">{intro_desc}</p>
      <svg class="arrow" viewBox="0 0 60 100"><use xlink:href="#icon-arrow" /></svg>
    </div>

    <!-- APPROACH SECTION -->
    <div class="module text_module left">
        <h2 style="color: #f5b331; font-size: 2em; font-weight: 900; margin-bottom: 0.5em;">NUESTRO ENFOQUE</h2>
        <p>{approach_text}</p>
    </div>

    <!-- FIBER IMAGES GALLERY (Part 1) -->
    <div class="module gallery">
        <div class="row uniformrow col3">
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (1).jpg" alt="Fibers"></div>
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (2).jpg" alt="Fibers"></div>
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (3).jpg" alt="Fibers"></div>
        </div>
    </div>

    <!-- MISSION & VISION -->
    <div class="module text_module right">
        <h2 style="color: #f5b331; font-size: 2em; font-weight: 900; margin-bottom: 0.5em;">MISIÓN Y VISIÓN</h2>
        <p><strong>Misión:</strong> {mission_text}</p>
        <p style="margin-top: 1em;"><strong>Visión:</strong> {vision_text}</p>
    </div>

    <!-- FIBER IMAGES GALLERY (Part 2) -->
    <div class="module gallery">
        <div class="row uniformrow col3">
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (4).jpg" alt="Fibers"></div>
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (5).jpg" alt="Fibers"></div>
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (6).jpg" alt="Fibers"></div>
        </div>
    </div>

    <!-- WHO WE ARE -->
    <div class="module text_module left">
        <h2 style="color: #f5b331; font-size: 2em; font-weight: 900; margin-bottom: 0.5em;">QUIÉNES SOMOS</h2>
        <p>{who_we_are}</p>
    </div>

    <!-- SPECIALTIES -->
    <div class="module text_module right">
        <h2 style="color: #f5b331; font-size: 2em; font-weight: 900; margin-bottom: 0.5em;">ESPECIALIDADES</h2>
        <ul style="list-style: disc; margin-left: 1.5em; line-height: 1.8em; color: #fff;">
            {specialties_html}
        </ul>
    </div>

    <!-- FIBER IMAGES GALLERY (Part 3) -->
    <div class="module gallery">
        <div class="row uniformrow col4">
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (7).jpg" alt="Fibers"></div>
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (8).jpg" alt="Fibers"></div>
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (9).jpg" alt="Fibers"></div>
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (10).JPG" alt="Fibers"></div>
        </div>
    </div>
    """

    # 4. Replace the old main content area
    # Looking for <section id="about"> ... <a class="send_us_an_email"
    content = re.sub(r'<section id="about">.*?<a class="send_us_an_email"', 
                    f'<section id="about"><div class="section_inner">{new_body}</div><a class="send_us_an_email"', 
                    content, flags=re.DOTALL)

    # 5. Update Email Link at the bottom
    content = content.replace('<span>SEND US AN EMAIL</span>', '<span>ESCRÍBENOS UN CORREO</span>')
    content = content.replace('<span>ESCR\u00cdBENOS UN CORREO</span>', '<span>ESCRÍBENOS UN CORREO</span>')
    # Update mailto
    content = re.sub(r'href="mailto:[^"]+"', 'href="mailto:serkan@interlooms.com"', content)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

redesign_about_page(r'd:\minadesign\elements\black white\about\index.html')
