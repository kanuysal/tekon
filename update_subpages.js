const fs = require('fs');

function updatePage(filename, mainTitle) {
    let content = fs.readFileSync(filename, 'utf8');

    // 1. Fix paths (remove ../../)
    content = content.replace(/\.\.\/\.\.\//g, './');
    content = content.replace('window.site_path = "./";', 'window.site_path = "./";'); // already covered by above but for clarity

    // 2. Header OBLIO -> INTERLOOMS
    content = content.replace(/<h1>OBLIO<\/h1>/g, '<h1>INTERLOOMS</h1>');

    // 3. Hamburger menu & Footer menu: Capabilities -> Colaboradores, update links, remove others
    // The structure is slightly different in subpages due to "selected" classes
    const menuPattern = /<li>\s*<a\s+[^>]*class="capabilities_link"[^>]*>CAPABILITIES<\/a>\s*<ul>[\s\S]*?<\/ul>\s*<\/li>/;
    const newMenu = `<li>
              <a
                href="./balkan.html"
                class="capabilities_link"
                >Colaboradores</a
              >

              <ul>
                <li>
                  <a href="./balkan.html">Balkan Recycling</a>
                </li>

                <li>
                  <a href="./kavurlar.html">Kavurlar Prensa</a>
                </li>
              </ul>
            </li>`;
    
    // Replace in header nav
    content = content.replace(menuPattern, newMenu);
    // Replace in footer nav (the structure might be slightly different or the same regex might catch it)
    content = content.replace(menuPattern, newMenu);

    // 4. Update Main Title
    if (filename === 'balkan.html') {
        content = content.replace(/<h1 class="outline_head">WEB&shy;SITES<\/h1>/, `<h1 class="outline_head">${mainTitle}</h1>`);
        content = content.replace(/<title>WEB&shy;SITES \/\/ OBLIO<\/title>/, `<title>${mainTitle} // INTERLOOMS</title>`);
    } else if (filename === 'kavurlar.html') {
        content = content.replace(/<h1 class="outline_head">MIXED REALITY<\/h1>/, `<h1 class="outline_head">${mainTitle}</h1>`);
        content = content.replace(/<title>MIXED REALITY \/\/ OBLIO<\/title>/, `<title>${mainTitle} // INTERLOOMS</title>`);
    }

    fs.writeFileSync(filename, content, 'utf8');
    console.log(`Updated ${filename} successfully.`);
}

updatePage('balkan.html', 'BALKAN RECYCLING');
updatePage('kavurlar.html', 'KAVURLAR PRENSA');
