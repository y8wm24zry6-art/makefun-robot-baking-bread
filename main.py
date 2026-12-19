import os, shutil
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
out_dir = "/output" if os.access("/", os.W_OK) else os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(src, os.path.join(out_dir, "entry.jpg"))
