#!/usr/bin/env python3
"""Remove photo backgrounds and crop to the subject.
Usage: cutout.py img1.jpg img2.png ... --out cut [--no-cut]
First time: pip install "rembg[cpu]" --break-system-packages  (model downloads from github.com)
Writes cut/<name>.png plus cut/check.png (cutouts on green so holes and leftovers show). LOOK at check.png."""
import sys,os,argparse
from PIL import Image
ap=argparse.ArgumentParser();ap.add_argument('inputs',nargs='+');ap.add_argument('--out',default='cut');ap.add_argument('--no-cut',action='store_true')
a=ap.parse_args();os.makedirs(a.out,exist_ok=True)
ses=None
if not a.no_cut:
    from rembg import remove,new_session
    ses=new_session('isnet-general-use')
outs=[]
for f in a.inputs:
    im=Image.open(f).convert('RGB')
    o=im.convert('RGBA') if a.no_cut else remove(im,session=ses)
    bb=o.getbbox()
    if bb:o=o.crop(bb)
    p=os.path.join(a.out,os.path.splitext(os.path.basename(f))[0]+'.png');o.save(p);outs.append(p);print(p,o.size)
W,H=300,420;sh=Image.new('RGB',(W*len(outs),H),(120,170,120))
for k,p in enumerate(outs):
    im=Image.open(p);im.thumbnail((W,H));sh.paste(im,(k*W+(W-im.width)//2,H-im.height),im)
sh.save(os.path.join(a.out,'check.png'));print('check sheet:',os.path.join(a.out,'check.png'))
