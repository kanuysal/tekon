import os

filepath = 'js/main.js'
if os.path.exists(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Disable SPA routing by renaming pushState
    # This forces the browser to handle link clicks normally.
    new_content = content.replace('.pushState(', '.disabled_pushState(')
    
    # 2. Fix asset path calculation
    # The JS likely uses "/assets/" or "assets/".
    # Since we are running on a local server (localhost:8000), 
    # using absolute paths "/assets/" will always point to the root assets folder
    # regardless of which subpage we are on.
    
    # We already changed " /assets/" to " assets/" in the previous step.
    # Let's change it back to "/assets/" so it's root-relative.
    # This is safe because we are using a local server.
    
    new_content = new_content.replace('"assets/', '"/assets/')
    new_content = new_content.replace("'assets/", "'/assets/")
    
    if new_content != content:
        print("Patched main.js: Disabled pushState and fixed asset paths to be root-relative.")
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
    else:
        print("No changes needed or patterns not found in main.js")
else:
    print("main.js not found")
