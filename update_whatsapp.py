import os

def update_whatsapp_number():
    old_number = "34633623632"
    new_number = "34633623632"
    
    root_dir = r"d:\minadesign\elements\black white"
    
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith(('.html', '.js', '.py')):
                filepath = os.path.join(root, file)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    if old_number in content:
                        print(f"Updating {filepath}")
                        new_content = content.replace(old_number, new_number)
                        with open(filepath, 'w', encoding='utf-8') as f:
                            f.write(new_content)
                except Exception as e:
                    print(f"Could not process {filepath}: {e}")

if __name__ == "__main__":
    update_whatsapp_number()
