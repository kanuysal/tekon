const fs = require('fs');

const filesToUpdate = [
    'index.html',
    'balkan.html',
    'kavurlar.html',
    'about/index.html',
    'work/index.html'
];

function updateBranding(filePath) {
    if (!fs.existsSync(filePath)) return;
    let content = fs.readFileSync(filePath, 'utf8');

    // 1. OBLIO -> INTERLOOMS (Global Case-Insensitive for text)
    content = content.replace(/OBLIO/gi, 'INTERLOOMS');
    content = content.replace(/oblio\.io/gi, 'interlooms.com');
    content = content.replace(/oblioio/gi, 'interlooms');

    // 2. Menu Structure
    // Find the CAPABILITIES link and its submenu
    const isRoot = !filePath.includes('/');
    const prefix = isRoot ? './' : '../';

    const menuRegex = /<li[^>]*>\s*<a[^>]*capabilities_link[^>]*>[\s\S]*?CAPABILITIES[\s\S]*?<\/a>\s*<ul>[\s\S]*?<\/ul>\s*<\/li>/gi;
    
    const newMenu = `<li>
              <a href="${prefix}balkan.html" class="capabilities_link">Colaboradores</a>
              <ul>
                <li><a href="${prefix}balkan.html">Balkan Recycling</a></li>
                <li><a href="${prefix}kavurlar.html">Kavurlar Prensa</a></li>
              </ul>
            </li>`;

    content = content.replace(menuRegex, newMenu);

    // 3. Remove other leftover items from any UL
    const removeItems = ['GAMES', 'CREATIVE TECH&shy;NOLOGY', 'INSTALL&shy;ATIONS', 'WEB&shy;SITES', 'MIXED REALITY'];
    removeItems.forEach(item => {
        const itemRegex = new RegExp(`<li>\\s*<a[^>]*>[\\s\\S]*?${item}[\\s\\S]*?<\\/a>\\s*<\\/li>`, 'gi');
        content = content.replace(itemRegex, '');
    });

    // 4. Specific link updates for the "OR VIEW ALL WORK" if it points to work/index.html
    // content = content.replace(/href="\.\/work\/index\.html"/g, `href="${prefix}work/index.html"`); // already handled mostly

    fs.writeFileSync(filePath, content, 'utf8');
    console.log(`Deep updated ${filePath}`);
}

filesToUpdate.forEach(updateBranding);
