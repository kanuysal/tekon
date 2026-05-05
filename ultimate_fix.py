import os
import re

repair_script = """
<script>
// Ultimate force navigation fix
document.addEventListener('click', function(e) {
    var link = e.target.closest('a');
    if (link && link.getAttribute('href') && !link.getAttribute('target') && !link.hasAttribute('download')) {
        var href = link.getAttribute('href');
        if (href.startsWith('.') || href.startsWith('/') || href.includes(window.location.host)) {
            // Bypass SPA routing by forcing a manual location change
            e.preventDefault();
            e.stopPropagation();
            window.location.href = href;
        }
    }
}, true);
</script>
"""

def repair_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if 'Ultimate force navigation fix' in content:
        return
    
    if 'Force natural browser navigation' in content:
        content = re.sub(r'<script>\s*// Force natural browser navigation.*?</script>', repair_script, content, flags=re.DOTALL)
    elif '</head>' in content:
        content = content.replace('</head>', repair_script + '</head>')
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Applied ultimate fix to {filepath}")

files = [
    'index.html',
    'about/index.html',
    'work/index.html',
    'capabilities/websites/index.html',
    'capabilities/mixed-reality/index.html',
    'capabilities/games/index.html',
    'capabilities/creative-technology/index.html',
    'capabilities/installations/index.html',
]

for f in files:
    full_path = os.path.join(os.getcwd(), f)
    if os.path.exists(full_path):
        repair_file(full_path)
