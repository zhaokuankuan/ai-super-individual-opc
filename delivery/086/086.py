from pathlib import Path
import tkinter as tk
from tkinter import filedialog,messagebox
from shutil import copyfileobj
def copy_to_new(root):
 files=sorted(p for p in root.iterdir() if p.is_file() and not p.is_symlink() and p.suffix.lower() in {'.png','.jpg','.jpeg'})
 return [(p,root/'photo-output'/f'photo-{i:03}{p.suffix}') for i,p in enumerate(files,1)]
def run():
 tk.Tk().withdraw()
 name=filedialog.askdirectory()
 if not name:return
 pairs=copy_to_new(Path(name))
 if not pairs or not messagebox.askyesno('确认仅复制到新目录', '\n'.join(f'{p.name} → {q.name}' for p,q in pairs)):return
 folder=pairs[0][1].parent
 if folder.exists():return messagebox.showwarning('停止','输出目录已存在')
 folder.mkdir()
 for p,q in pairs:
  with p.open('rb') as f,q.open('xb') as g:copyfileobj(f,g)
 messagebox.showinfo('完成',str(folder))
if __name__=='__main__':run()
