#!/usr/bin/env python3
"""Build the lookbook page from products.json (see assets/products.example.json).
Usage: build_site.py products.json --out page.html
Image paths in the JSON are relative to the JSON file. Prices are numbers (never invent real prices; label placeholders to the user)."""
import json,sys,os,io,base64,argparse,subprocess,tempfile
from PIL import Image
ap=argparse.ArgumentParser();ap.add_argument('json');ap.add_argument('--out',default='page.html');a=ap.parse_args()
d=json.load(open(a.json));base=os.path.dirname(os.path.abspath(a.json))
tpl=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','template.html')).read()
def chk(x):
    if any(c in str(x) for c in '<>"'):sys.exit('Remove < > " from text: '+str(x))
    return str(x)
looks,imgs,hts=[],[],[]
for l in d['looks']:
    im=Image.open(os.path.join(base,l['image'])).convert('RGBA');im.thumbnail((640,860))
    b=io.BytesIO();im.save(b,'WEBP',quality=82,method=6);imgs.append('data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode())
    looks.append({'n':chk(l['name']),'i':[[chk(t['name']),chk(t.get('category','')),t['price'],t.get('spot',[.5,.5])] for t in l['items']]});hts.append(round(l.get('height',2.5)*d.get('scale',1),2))
if not 2<=len(looks)<=12:sys.exit('Use 2 to 12 looks')
disc=d.get('discount_percent',10)
rep={'__TITLE__':chk(d.get('title',d['brand'])),'__SEARCH__':chk(d.get('description','An interactive 3D lookbook. Drag the ring, open a look, see prices and add items to the bag.')),
'__BRAND__':chk(d['brand']).upper(),'__PLACE__':chk(d.get('place','Collections')),'__TAGLINE__':chk(d.get('tagline','Thank you for looking')),'__CUR__':chk(d.get('currency','$')),
'__DISC__':str(disc/100),'__ACCENT__':chk(d.get('accent','#161616')),'__BGEDGE__':chk(d.get('background_edge','#ffffff')),'__DISCP__':str(disc),'__LOOKS__':json.dumps(looks,ensure_ascii=False),'__IMAGES__':json.dumps(imgs),'__HEIGHTS__':json.dumps(hts)}
for k,v in rep.items():tpl=tpl.replace(k,v)
open(a.out,'w').write(tpl)
import re;js=re.findall(r'<script>(.*?)</script>',tpl,re.S)[-1];t=tempfile.NamedTemporaryFile('w',suffix='.js',delete=False);t.write(js);t.close()
r=subprocess.run(['node','--check',t.name],capture_output=True,text=True)
print('wrote',a.out,len(tpl)//1024,'KB','| syntax OK' if r.returncode==0 else '| SYNTAX ERROR\n'+r.stderr)
