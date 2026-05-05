const fs = require('fs');

let content = fs.readFileSync('index.html', 'utf8');

// 1. Header OBLIO -> INTERLOOMS
content = content.replace('<h1>OBLIO</h1>', '<h1>INTERLOOMS</h1>');

// 2. Hamburger menu: Capabilities -> Colaboradores, update links, remove others
const menuPattern = /<a\s+href="\.\/capabilities\/websites\/index\.html"\s+class="capabilities_link"\s*>CAPABILITIES<\/a>\s*<ul>[\s\S]*?<\/ul>/;
const newMenu = `<a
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
              </ul>`;
content = content.replace(menuPattern, newMenu);

// 3. WHAT WE DO -> BALKAN RECYCLING
content = content.replace('<h1 class="outline_head">WHAT<br />WE DO</h1>', '<h1 class="outline_head">BALKAN<br />RECYCLING</h1>');
content = content.replace('OUR CAPABILITIES\n            </button>', 'DESCUBRE\n            </button>');

// For the 5 items in capabilities, replace hrefs to ./balkan.html
const capBlockRegex = /<ul class="billboards" id="capabilities_billboards">[\s\S]*?<\/ul>/;
const capBlockMatch = content.match(capBlockRegex);
if (capBlockMatch) {
    let capHtml = capBlockMatch[0];
    capHtml = capHtml.replace(/href="\.\/capabilities\/[^"]+"/g, 'href="./balkan.html"');
    content = content.replace(capBlockRegex, capHtml);
}

// 4. LATEST WORK -> KAVURLAR PRENSA
content = content.replace('<h1 class="outline_head">LATEST<br />WORK</h1>', '<h1 class="outline_head">KAVURLAR<br />PRENSA</h1>');
content = content.replace('FEATURED PROJECTS\n              <svg', 'DESCUBRE\n              <svg');

// For the 6 items in latest work, replace hrefs to ./kavurlar.html
const projBlockRegex = /<ul class="billboards" id="project_billboards">[\s\S]*?<\/ul>/;
const projBlockMatch = content.match(projBlockRegex);
if (projBlockMatch) {
    let projHtml = projBlockMatch[0];
    projHtml = projHtml.replace(/href="\.\/work\/[^"]+"/g, 'href="./kavurlar.html"');
    content = content.replace(projBlockRegex, projHtml);
}

fs.writeFileSync('index.html', content, 'utf8');
console.log('Updated index.html successfully.');
