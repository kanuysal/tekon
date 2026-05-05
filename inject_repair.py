import os

repair_script = """
<script>
// Force natural browser navigation for all internal links to bypass broken SPA routing
document.addEventListener('click', function(e) {
    var link = e.target.closest('a');
    if (link && link.getAttribute('href') && !link.getAttribute('target') && !link.hasAttribute('download')) {
        var href = link.getAttribute('href');
        // If it's a relative link or same-origin link, force navigation
        if (href.startsWith('.') || href.startsWith('/') || href.includes(window.location.host)) {
            e.stopPropagation();
            // We allow the default behavior to happen by stopping propagation to the SPA's listeners
        }
    }
}, true); // Use capture phase to intercept before the SPA
</script>
"""

def repair_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if 'Force natural browser navigation' in content:
        return
        
    if '</head>' in content:
        new_content = content.replace('</head>', repair_script + '</head>')
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Injected repair script into {filepath}")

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
