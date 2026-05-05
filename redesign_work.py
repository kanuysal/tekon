import os
import re

def redesign_work_page(filepath):
    print(f"Redesigning work page: {filepath}")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update Title and Description
    content = content.replace('<h1 class="outline_head">ALL WORK</h1>', '<h1 class="outline_head">TRABAJOS</h1>')
    
    new_desc = """En INTERLOOMS, nos enorgullece formar equipo con Balkan Makina, líder en maquinaria de reciclaje textil, y Kavurlar Press Makina, un actor indispensable del sistema. Continuamos nuestra colaboración en América Latina, sirviendo a las empresas más valiosas y reconocidas del sector en Europa, el Norte de África y Asia Central."""
    content = content.replace('<p>.</p>', f'<p style="font-size: 1.5em; line-height: 1.6em; max-width: 800px; margin-top: 2em;">{new_desc}</p>')

    # 2. Remove the project list grid
    content = re.sub(r'<ul class="project_list module">.*?</ul>', '', content, flags=re.DOTALL)

    # 3. Add the new "Colaboradores" content after the header module
    new_content = """
    <!-- BALKAN SECTION -->
    <div class="module text_module left" style="margin-top: 5em;">
        <h2 style="color: #f5b331; font-size: 2em; font-weight: 900;">BALKAN RECYCLING</h2>
        <p>Líder en maquinaria de tracción y sistemas de alimentación para el reciclaje textil.</p>
    </div>
    <div class="module gallery">
        <div class="row uniformrow col3">
            <div class="size_wrapper square">
                <a href="../balkan.html"><img class="lazy" data-src="../assets/uploads/projects/balkan/dt30-2023 Pulling.jpg" alt="Balkan"></a>
            </div>
            <div class="size_wrapper square">
                <a href="../balkan.html"><img class="lazy" data-src="../assets/uploads/projects/balkan/dt70 feeding.png" alt="Balkan"></a>
            </div>
            <div class="size_wrapper square">
                <a href="../balkan.html"><img class="lazy" data-src="../assets/uploads/projects/balkan/dt80 box.jpg" alt="Balkan"></a>
            </div>
        </div>
    </div>

    <!-- KAVURLAR SECTION -->
    <div class="module text_module right" style="margin-top: 5em;">
        <h2 style="color: #f5b331; font-size: 2em; font-weight: 900;">KAVURLAR PRENSA</h2>
        <p>Especialistas en sistemas de prensado y empacado industrial de alto rendimiento.</p>
    </div>
    <div class="module gallery">
        <div class="row uniformrow col3">
            <div class="size_wrapper square">
                <a href="../kavurlar.html"><img class="lazy" data-src="../assets/uploads/projects/kavurlar/single-box.jpg" alt="Kavurlar"></a>
            </div>
            <div class="size_wrapper square">
                <a href="../kavurlar.html"><img class="lazy" data-src="../assets/uploads/projects/kavurlar/double-box.jpg" alt="Kavurlar"></a>
            </div>
            <div class="size_wrapper square">
                <a href="../kavurlar.html"><img class="lazy" data-src="../assets/uploads/projects/kavurlar/horizontal-baling.jpg" alt="Kavurlar"></a>
            </div>
        </div>
    </div>
    """
    
    # Inject before </section> or after the header module
    # Let's find the closing tag of the header module
    content = content.replace('</svg>\n    </div>', '</svg>\n    </div>' + new_content)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

redesign_work_page(r'd:\minadesign\elements\black white\work\index.html')
