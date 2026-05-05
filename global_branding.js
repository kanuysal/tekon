const fs = require('fs');
const path = require('path');

const rootDir = './';
const filesToUpdate = [
    'index.html',
    'balkan.html',
    'kavurlar.html',
    'about/index.html',
    'work/index.html'
];

function updateGlobalBranding(filePath) {
    if (!fs.existsSync(filePath)) return;
    let content = fs.readFileSync(filePath, 'utf8');

    // 1. OBLIO -> INTERLOOMS
    content = content.replace(/OBLIO/g, 'INTERLOOMS');
    content = content.replace(/oblio\.io/g, 'interlooms.com');
    content = content.replace(/oblioio/g, 'interlooms');

    // 2. Capabilities -> Colaboradores (in menus)
    // We already have a specific logic for this in previous scripts, 
    // but let's make sure it's consistent.
    const menuPattern = /<li>\s*<a\s+[^>]*class="capabilities_link"[^>]*>CAPABILITIES<\/a>\s*<ul>[\s\S]*?<\/ul>\s*<\/li>/g;
    const subMenuPattern = /<a\s+[^>]*class="capabilities_link"[^>]*>CAPABILITIES<\/a>\s*<ul>[\s\S]*?<\/ul>/g;
    
    const isRoot = !filePath.includes('/');
    const prefix = isRoot ? './' : '../';

    const newMenu = `<li>
              <a
                href="${prefix}balkan.html"
                class="capabilities_link"
                >Colaboradores</a
              >

              <ul>
                <li>
                  <a href="${prefix}balkan.html">Balkan Recycling</a>
                </li>

                <li>
                  <a href="${prefix}kavurlar.html">Kavurlar Prensa</a>
                </li>
              </ul>
            </li>`;

    content = content.replace(menuPattern, newMenu);
    content = content.replace(subMenuPattern, newMenu); // Fallback for different nesting

    // 3. Remove specific items if they still exist in any list
    content = content.replace(/<li>\s*<a[^>]*>GAMES<\/a>\s*<\/li>/gi, '');
    content = content.replace(/<li>\s*<a[^>]*>CREATIVE TECH&shy;NOLOGY<\/a>\s*<\/li>/gi, '');
    content = content.replace(/<li>\s*<a[^>]*>INSTALL&shy;ATIONS<\/a>\s*<\/li>/gi, '');

    fs.writeFileSync(filePath, content, 'utf8');
    console.log(`Updated branding in ${filePath}`);
}

filesToUpdate.forEach(updateGlobalBranding);
