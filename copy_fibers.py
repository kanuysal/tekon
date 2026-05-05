import os
import shutil

def copy_fibers_images():
    src = r"D:\minadesign\interlooms\info\images\fibers"
    dst = r"d:\minadesign\elements\black white\assets\uploads\projects\fibers"
    
    if not os.path.exists(dst):
        os.makedirs(dst)
        
    for item in os.listdir(src):
        s = os.path.join(src, item)
        d = os.path.join(dst, item)
        if os.path.isfile(s):
            shutil.copy2(s, d)
            print(f"Copied {item}")

copy_fibers_images()
