'''Tanlangan asosiy matn/fon ranglari kontrastini tekshiradi (to‘liq WCAG audit emas).'''
import json
from pathlib import Path

def lum(c):
    a=[int(c[i:i+2],16)/255 for i in (0,2,4)]
    return sum(x*w for x,w in zip([x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in a],[.2126,.7152,.0722]))
pairs=[('light text','172432','f5f7fa'),('light muted','4d6072','f5f7fa'),('light accent','075d86','ffffff'),('light primary','ffffff','075d86'),('light active','984800','e4f0f6'),('light green','08734a','e4f0f6'),('dark text','e8edf2','101820'),('dark muted','b0becd','172431'),('dark accent','67d1fa','172431'),('dark primary','101820','67d1fa'),('dark active','ffbe60','223d50'),('dark green','71e5ad','223d50')]
result=[]
for n,a,b in pairs:
    x,y=sorted([lum(a),lum(b)]);r=(y+.05)/(x+.05);assert r>=4.5,(n,r);result.append({'pair':n,'contrast':round(r,2)})
Path(__file__).with_name('contrast-results.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
