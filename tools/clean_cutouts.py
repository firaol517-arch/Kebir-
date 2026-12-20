#!/usr/bin/env python3
"""Tidy rembg cutouts of mannequin / product photos: keep the largest blob (drops stray rods), fill holes, smooth edges,
optionally crop the bottom (when dark trousers were eaten by the mask) and fade the hem so cut-off figures look intentional.
Usage: clean_cutouts.py cut/a.png cut/b.png ... --out clean [--keep 7=0.70 --keep 9=0.68] [--fade 0.16]
Output: clean/look01.png, look02.png ... in the order given. --keep N=F keeps the top F of look N (1-based)."""
import argparse,os,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as ndi
ap=argparse.ArgumentParser();ap.add_argument('inputs',nargs='+');ap.add_argument('--out',default='clean');ap.add_argument('--keep',action='append',default=[]);ap.add_argument('--fade',type=float,default=.16)
a=ap.parse_args();os.makedirs(a.out,exist_ok=True);keep={int(k):float(v) for k,v in (x.split('=') for x in a.keep)}
for n,f in enumerate(a.inputs,1):
    im=Image.open(f).convert('RGBA');m=np.array(im.getchannel('A'))>120;lab,c=ndi.label(m)
    if c>1:m=lab==(1+int(np.argmax(ndi.sum(m,lab,range(1,c+1)))))
    m=ndi.binary_opening(ndi.binary_fill_holes(m),iterations=2);ys=np.where(m.any(axis=1))[0];y0,y1=ys.min(),ys.max()
    if n in keep:y1=int(y0+(y1-y0)*keep[n]);m[y1+1:]=False
    al=np.array(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))).astype(float);fd=int((y1-y0)*a.fade)
    for y in range(max(0,y1-fd),min(al.shape[0],y1+1)):al[y]*=max(0,1-(y-(y1-fd))/max(1,fd))**1.2
    im.putalpha(Image.fromarray(al.astype('uint8')));im=im.crop(im.getbbox());p=os.path.join(a.out,f'look{n:02d}.png');im.save(p);print(p,im.size)
