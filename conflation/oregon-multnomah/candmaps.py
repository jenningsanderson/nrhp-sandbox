#!/usr/bin/env python3
import json
from pathlib import Path
from PIL import Image, ImageDraw
from shapely.geometry import shape
from shapely.ops import transform as shp_transform
from pyproj import Transformer
TO_UTM=Transformer.from_crs("EPSG:4326","EPSG:32610",always_xy=True)
d=json.load(open(Path(__file__).parent/'phase1.json'))
out=Path(__file__).parent/'pages'; out.mkdir(exist_ok=True)
W=1100
for ref,rec in d['records'].items():
    lon,lat=rec['nrhpPoint']; cx,cy=TO_UTM.transform(lon,lat)
    old=[c for c in rec['candidates'] if c['isOldGers']]
    # centre/span on old (or exact-address candidate)
    focus=old[0] if old else rec['candidates'][0]
    g0=shp_transform(TO_UTM.transform,shape(focus['geometry'])); b=g0.bounds
    mx,my=(b[0]+b[2])/2,(b[1]+b[3])/2; span=max(b[2]-b[0],b[3]-b[1],70)*0.85
    def XY(x,y): return ((x-mx)/span*0.5+0.5)*W, (0.5-(y-my)/span*0.5)*W
    img=Image.new('RGB',(W,W+70),(245,243,238)); dr=ImageDraw.Draw(img)
    dr.text((10,8),f"{ref} {rec['held']['name']} {rec['held']['address']}",fill=(0,0,0))
    dr.text((10,26),"red=old GERS green=contains exact address blue dot=exact address X=NRHP point; N up",fill=(60,60,60))
    dr.text((10,44),f"span {span*2:.0f}m, centre rel NRHP ({mx-cx:.0f},{my-cy:.0f})m",fill=(60,60,60))
    img2=Image.new('RGB',(W,W),(245,243,238)); d2=ImageDraw.Draw(img2)
    n=0
    for c in rec['candidates']:
        g=shp_transform(TO_UTM.transform,shape(c['geometry']))
        if abs(g.centroid.x-mx)>span*1.4 or abs(g.centroid.y-my)>span*1.4: continue
        polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
        col=(200,40,40) if c['isOldGers'] else ((30,150,60) if any(a['exact'] and a['inside'] for a in c['nearAddresses']) else (150,150,150))
        for p in polys:
            pts=[XY(x,y) for x,y in p.exterior.coords]
            d2.polygon(pts,fill=tuple(min(255,v+90) for v in col),outline=col,width=3 if col!=(150,150,150) else 1)
            for hole in p.interiors:
                d2.polygon([XY(x,y) for x,y in hole.coords],fill=(245,243,238),outline=col)
        cen=g.centroid; px,py=XY(cen.x,cen.y)
        if 0<px<W and 0<py<W:
            d2.text((px-40,py-14),c['gers'][:8],fill=(0,0,0))
            d2.text((px-40,py),f"{c['areaM2']:.0f}m2 {c['mrrShortM']:.0f}x{c['mrrLongM']:.0f} h{c['height']}",fill=(0,0,0))
            addr=[f"{a['number']} {a['street']}" for a in c['nearAddresses'] if a['inside']][:2]
            if addr: d2.text((px-40,py+14),'; '.join(addr)[:44],fill=(0,0,160))
        n+=1
        if n>=16: break
    px,py=XY(cx,cy)
    if 0<px<W and 0<py<W:
        d2.line([px-10,py-10,px+10,py+10],fill=(0,0,0),width=3); d2.line([px-10,py+10,px+10,py-10],fill=(0,0,0),width=3)
    for a in rec['exactAddresses'][:3]:
        ax_,ay_=TO_UTM.transform(*a['lonlat']); px,py=XY(ax_,ay_)
        if 0<px<W and 0<py<W:
            d2.ellipse([px-7,py-7,px+7,py+7],fill=(0,0,220))
            d2.text((px+10,py),f"{a['number']} {a['street']}",fill=(0,0,220))
    img.paste(img2,(0,70)); img.save(out/f'{ref}-candidates.png')
    print(ref)
