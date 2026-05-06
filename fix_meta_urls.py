import os
import re

def fix_meta_urls():
    base_url = "https://interlooms.com/"
    root_dir = r"d:\minadesign\elements\black white"
    
    # Patterns to match relative paths in meta tags
    # Matches content="./assets/..." or content="../assets/..." or content="assets/..."
    # Specifically for uploads/projects since those are the OG images
    pattern = re.compile(r'content="(\.\/|\.\.\/|assets\/)(assets\/uploads\/projects\/[^"]+)"')
    
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith('.html'):
                filepath = os.path.join(root, file)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    # We want to replace paths that are in meta tags or itemprop
                    # The pattern above is a bit generic, let's make it more specific to meta tags
                    new_content = content
                    
                    # Replace og:image, twitter:image (or web:image here), itemprop="image"
                    # Example: <meta property="og:image" content="./assets/uploads/projects/kavurlar/double-box.jpg" />
                    
                    def replace_func(match):
                        prefix = match.group(1) # ./ or ../ or assets/
                        path = match.group(2)   # assets/uploads/projects/... or uploads/projects/...
                        
                        # If it matched "assets/" as group 1, then group 2 starts with "assets/" too? 
                        # Wait, the regex (assets\/)(assets\/...) would match assets/assets/...
                        # Let's refine the regex.
                        return f'content="{base_url}{path if "assets/" in path else "assets/" + path}"'

                    # Better regex:
                    # Look for content="..." inside a tag that has og:image, twitter, image, etc.
                    # But simpler: just replace content="./assets/uploads/" or content="../assets/uploads/"
                    
                    new_content = re.sub(r'content="\.\/assets\/uploads\/projects\/', f'content="{base_url}assets/uploads/projects/', new_content)
                    new_content = re.sub(r'content="\.\.\/assets\/uploads\/projects\/', f'content="{base_url}assets/uploads/projects/', new_content)
                    
                    if new_content != content:
                        print(f"Updating meta URLs in {filepath}")
                        with open(filepath, 'w', encoding='utf-8') as f:
                            f.write(new_content)
                except Exception as e:
                    print(f"Error processing {filepath}: {e}")

if __name__ == "__main__":
    fix_meta_urls()
