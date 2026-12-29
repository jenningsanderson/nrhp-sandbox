import json,math
from pathlib import Path
from PIL import Image,ImageDraw
from shapely.geometry import shape
ROOT=Path(__file__).resolve().parents[2]
phase=json.load(open(ROOT/'conflation/rosebud-chouteau-churn/phase1.json'))
d=json.load(open(ROOT/'conflation/rosebud-chouteau-churn/phase1b.json'))
# centers: NRHP point, except zoomed views list
views={'90000086':[(-106.6809,46.2617,220),(-106.6796,46.2620,180)],
'90000087':[(-106.69027,46.26625,180)],
'94001068':[(-107.37194,46.57723,260)],
'80002407':[(-110.66134,47.81708,260),(-110.6665,47.8178,320)],
'76001121':[(-110.66977,47.81431,300),(-110.6680,47.8174,320)],
'80002410':[(-110.28983,47.54356,260)]}
for ref,vs in views.items():
  for vi,(lon0,lat0,R) in enumerate(vs):
    W=H=900; img=Image.new('RGB',(W,H),(245,243,235)); dr=ImageDraw.Draw(img)
    def xy(lon,lat): return (W/2+(lon-lon0)*75000/R*W/2, H/2-(lat-lat0)*111000/R*H/2)
    for b in d[ref]['buildings']:
        g=shape(b['geometry']); cx,cy=g.centroid.x,g.centroid.y
        if math.hypot((cx-lon0)*75000,(cy-lat0)*111000)>R: continue
        polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
        for p in polys:
            pts=[xy(x,y) for x,y in p.exterior.coords]
            dr.polygon(pts,fill=(190,200,215),outline=(60,70,90))
        x,y=xy(cx,cy); dr.text((x+2,y),f"{b['gers'][:6]} {b['area']:.0f}m2",fill=(0,0,80))
    for a in d[ref]['addresses']:
        if math.hypot((a['lonlat'][0]-lon0)*75000,(a['lonlat'][1]-lat0)*111000)>R: continue
        x,y=xy(*a['lonlat']); dr.ellipse([x-3,y-3,x+3,y+3],fill=(200,0,0))
        dr.text((x+4,y-6),f"{a['number']} {a['street']}",fill=(160,0,0))
    for p in d[ref]['places']:
        if not p['name']: continue
        if math.hypot((p['lonlat'][0]-lon0)*75000,(p['lonlat'][1]-lat0)*111000)>R: continue
        x,y=xy(*p['lonlat']); dr.ellipse([x-4,y-4,x+4,y+4],fill=(0,140,0))
        dr.text((x+5,y+4),p['name'][:34],fill=(0,100,0))
    q=phase['records'][ref]['queue']; x,y=xy(q['lon'],q['lat'])
    dr.ellipse([x-7,y-7,x+7,y+7],outline=(255,0,255),width=3); dr.text((x+9,y),'NRHP pt',fill=(255,0,255))
    dr.text((10,10),f"{ref} {q['name']} {q['address']} view{vi} R={R}m N up",fill=(0,0,0))
    img.save(ROOT/f'conflation/rosebud-chouteau-churn/pages/{ref}-candidates{vi}.png')
print('done')
