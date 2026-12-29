import json,math
from pathlib import Path
from PIL import Image,ImageDraw
HERE=Path(__file__).parent
d=json.load(open(HERE/'phase1.json'))
def xy(lon,lat,lon0,lat0): return ((lon-lon0)*111320*math.cos(math.radians(lat0)),(lat-lat0)*110540)
for ref,r in d['records'].items():
 t=r['target']; lon0,lat0=t['lon'],t['lat']
 cands=[c for c in r['candidates'] if c['distanceM']<=120][:14]
 pts=[(0,0)]
 polys=[]
 for c in cands:
  g=c['geometry']; rings=g['coordinates'] if g['type']=='Polygon' else [p[0] for p in g['coordinates']]
  if g['type']=='Polygon': rings=[rings[0]]
  pp=[[xy(p[0],p[1],lon0,lat0) for p in ring] for ring in rings]
  polys.append((c,pp)); pts+=[p for ring in pp for p in ring]
 xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
 # cap extent 160m
 xs=[max(-85,min(85,x)) for x in xs]; ys=[max(-85,min(85,y)) for y in ys]
 W,H=1000,760; s=min((W-40)/(max(xs)-min(xs) or 1),(H-90)/(max(ys)-min(ys) or 1))
 def P(p): return (20+(p[0]-min(xs))*s, H-50-(p[1]-min(ys))*s)
 img=Image.new('RGB',(W,H),(245,243,238)); dr=ImageDraw.Draw(img)
 dr.text((10,8),f"{ref} {t['name']} | {t['address']} {t['city']}  N up, red=NRHP pt, orange=OLD, blue=unclaimed, grey=claimed",fill=(0,0,0))
 dr.text((10,26),t['heldReason'][:150],fill=(90,0,0))
 for i,(c,pp) in enumerate(polys):
  col=(230,120,0) if c['isOldGers'] else ((160,160,160) if c['alreadyInIndexCounty'] else (40,90,200))
  for ring in pp:
   dr.polygon([P(p) for p in ring],outline=col,width=3 if i<6 else 1)
  cx,cy=P(xy(c['centroid'][0],c['centroid'][1],lon0,lat0))
  dr.text((cx-28,cy-6),f"{i}:{c['gers'][:6]} {int(c['areaM2'])}m2",fill=col)
  if c['name']: dr.text((cx-28,cy+6),c['name'][:26],fill=col)
  aa=[a for a in c['nearAddresses'] if a['inside']]
  if aa: dr.text((cx-28,cy+18),f"{aa[0]['number']} {aa[0]['street']}"[:26],fill=(0,110,0))
 x,y=P((0,0)); dr.ellipse([x-6,y-6,x+6,y+6],fill=(220,0,0))
 # address points near
 for a in r['nearAddressesToPoint'][:10]:
  x,y=P(xy(a['lonlat'][0],a['lonlat'][1],lon0,lat0)); dr.ellipse([x-3,y-3,x+3,y+3],fill=(0,150,0))
 img.save(HERE/'pages'/f'{ref}-candidates.png')
print('maps',len(d['records']))
