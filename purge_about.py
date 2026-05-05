import os
import re

def purge_and_redesign_about(filepath):
    print(f"Purging and redesigning About page: {filepath}")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Define the new Spanish content
    intro_title = "Innovando Textiles con Propósito"
    
    approach_title = "NUESTRO ENFOQUE"
    approach_text = "Somos un equipo apasionado de expertos textiles y diseñadores de moda, liderados por un ingeniero textil con Ph.D. y más de 14 años de experiencia en la industria. Desde hilos de algodón reciclado y tejidos de primera calidad hasta vestidos de novia personalizados, combinamos la innovación científica con el diseño de alta gama. Ya sea que busque materiales sostenibles o consultoría de moda, ofrecemos soluciones globales con un toque personal."
    
    mission_title = "NUESTRA MISIÓN"
    mission_text = "Liderar la industria textil hacia un futuro más sostenible y de alta calidad, combinando el conocimiento científico con la visión artística."
    
    vision_title = "NUESTRA VISIÓN"
    vision_text = "Un mundo donde los materiales reciclados y el diseño innovador creen belleza sin compromisos."
    
    who_we_are_title = "QUIÉNES SOMOS"
    who_we_are_text = "Con una profunda pasión por los textiles y la sostenibilidad, nuestra consultoría aporta más de 14 años de experiencia práctica en el reciclaje textil, la innovación de fibras y la producción de telas de primera calidad. Fundada por un ingeniero textil con Ph.D., nuestro equipo de cuatro personas incluye expertos en diseño de moda que no solo son creativos, sino que también cuentan con habilidades técnicas en cada paso del proceso textil."
    
    specialties = [
        "Telas no tejidas en una amplia gama",
        "Pañales y productos sanitarios (marcas blancas)",
        "Fibras e hilos de algodón reciclado",
        "Telas tejidas de calidad premium",
        "Producción de vestidos de novia y trajes de boda",
        "Consultoría en abastecimiento y fabricación textil",
        "Comercio internacional y logística"
    ]
    specialties_html = "".join([f"<li>{s}</li>" for s in specialties])

    # Construct the new section body
    new_about_section = f"""
<section id="about">
  <div class="section_inner">
    
    <!-- HEADER -->
    <div class="module text_module header_module no_client">
      <h1 class="outline_head">INTERLOOMS</h1>
      <p style="font-size: 2em; color: #f5b331; font-weight: 900; margin-top: 0.5em; text-transform: uppercase;">{intro_title}</p>
      <svg class="arrow" viewBox="0 0 60 100"><use xlink:href="#icon-arrow" /></svg>
    </div>

    <!-- 1. APPROACH -->
    <div class="module text_module left">
        <h2 style="color: #f5b331; font-size: 2.5em; font-weight: 900; margin-bottom: 0.5em;">{approach_title}</h2>
        <p style="font-size: 1.2em; line-height: 1.8em;">{approach_text}</p>
    </div>

    <!-- IMAGE GRID 1 -->
    <div class="module gallery">
        <div class="row uniformrow col3">
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (1).jpg" alt="Fibers"></div>
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (2).jpg" alt="Fibers"></div>
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (3).jpg" alt="Fibers"></div>
        </div>
    </div>

    <!-- 2. MISSION & VISION -->
    <div class="module text_module" style="text-align: center; margin: 4em auto; max-width: 1000px;">
        <div style="margin-bottom: 4em;">
            <h2 style="color: #f5b331; font-size: 2.5em; font-weight: 900; margin-bottom: 0.5em;">{mission_title}</h2>
            <p style="font-size: 1.8em; font-style: italic; line-height: 1.4em; color: #fff;">"{mission_text}"</p>
        </div>
        <div>
            <h2 style="color: #f5b331; font-size: 2.5em; font-weight: 900; margin-bottom: 0.5em;">{vision_title}</h2>
            <p style="font-size: 1.8em; font-style: italic; line-height: 1.4em; color: #fff;">"{vision_text}"</p>
        </div>
    </div>

    <!-- IMAGE GRID 2 -->
    <div class="module gallery">
        <div class="row uniformrow col3">
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (4).jpg" alt="Fibers"></div>
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (5).jpg" alt="Fibers"></div>
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (6).jpg" alt="Fibers"></div>
        </div>
    </div>

    <!-- 3. WHO WE ARE -->
    <div class="module text_module right" style="margin-top: 5em;">
        <h2 style="color: #f5b331; font-size: 2.5em; font-weight: 900; margin-bottom: 0.5em;">{who_we_are_title}</h2>
        <p style="font-size: 1.2em; line-height: 1.8em;">{who_we_are_text}</p>
    </div>

    <!-- 4. SPECIALTIES -->
    <div class="module text_module left" style="margin-top: 5em;">
        <h2 style="color: #f5b331; font-size: 2.5em; font-weight: 900; margin-bottom: 1em;">ESPECIALIDADES</h2>
        <ul style="list-style: none; padding: 0; font-size: 1.3em; line-height: 2em; color: #fff;">
            {specialties_html.replace('<li>', '<li style="margin-bottom: 0.5em; padding-left: 1.5em; position: relative;"><span style="position: absolute; left: 0; color: #f5b331;">•</span>')}
        </ul>
    </div>

    <!-- IMAGE GRID 3 -->
    <div class="module gallery">
        <div class="row uniformrow col4">
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (7).jpg" alt="Fibers"></div>
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (8).jpg" alt="Fibers"></div>
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (9).jpg" alt="Fibers"></div>
            <div class="size_wrapper square"><img class="lazy" data-src="../assets/uploads/projects/fibers/fibers (10).JPG" alt="Fibers"></div>
        </div>
    </div>

    <!-- FOOTER CTA -->
    <div style="margin: 10em 0; text-align: center;">
        <a href="mailto:serkan@interlooms.com" class="send_us_an_email" style="display: inline-flex; align-items: center; justify-content: center; width: 300px; height: 300px; border: 2px solid #fff; border-radius: 50%; text-decoration: none; color: #fff; transition: all 0.3s ease;">
            <span style="font-size: 1.2em; font-weight: 700; text-transform: uppercase; text-align: center; width: 80%;">ENVÍANOS UN CORREO</span>
        </a>
    </div>

  </div>
</section>
"""

    # Replace the entire <main id="shell"> content
    content = re.sub(r'<main id="shell">.*?</main>', f'<main id="shell">{new_about_section}</main>', content, flags=re.DOTALL)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

purge_and_redesign_about(r'd:\minadesign\elements\black white\about\index.html')
