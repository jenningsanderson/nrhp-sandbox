import json, math
from pathlib import Path
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[2]
phase=json.load(open(Path(__file__).with_name('phase1.json')))
p1b=json.load(open(Path(__file__).with_name('phase1b.json')))
for ref,rec in phase['records'].items():
    q=rec['queue']; lon0,lat0=q['lon'],q['lat']
    def xy(lon,lat): return ((lon-lon0)*111320*math.cos(math.radians(lat0)),(lat-lat0)*110540)
    bs=p1b[ref]['buildings'][:14]
    named=p1b[ref]['namedBuildings']
    allb={b['gers']:b for b in bs+named}
    pts=[(0,0)]
    polys=[]
    for b in allb.values():
        g=b['geometry']; rings=g['coordinates'] if g['type']=='Polygon' else [p[0] for p in g['coordinates']]
        for ring in rings:
            pp=[xy(lon,lat) for lon,lat in ring]; polys.append((b,pp)); pts+=pp
    for a in p1b[ref]['keyAddresses'][:8]: pts.append((a['dxM'],a['dyM']))
    for p in p1b[ref]['keyPlaces'][:8]: pts.append((p['dxM'],p['dyM']))
    # cap extent 650m
    pts=[p for p in pts if abs(p[0])<700 and abs(p[1])<700]
    minx=min(p[0] for p in pts)-30; maxx=max(p[0] for p in pts)+30
    miny=min(p[1] for p in pts)-30; maxy=max(p[1] for p in pts)+30
    W,H=1100,900; s=min(W/(maxx-minx),H/(maxy-miny))
    def px(p): return ((p[0]-minx)*s,H-(p[1]-miny)*s)
    img=Image.new('RGB',(W,H),(245,242,235)); dr=ImageDraw.Draw(img)
    for b,pp in polys:
        if any(abs(p[0])>700 or abs(p[1])>700 for p in pp): continue
        dr.polygon([px(p) for p in pp],fill=(190,205,225),outline=(40,60,110),width=2)
        cx,cy=px((b['dxM'],b['dyM']))
        dr.text((cx+3,cy-6),f"{b['gers'][:8]} {b['distM']}m {b['area']}m2 {b['name'] or ''}",fill=(20,20,20))
    for a in p1b[ref]['keyAddresses'][:8]:
        x,y=px((a['dxM'],a['dyM'])); dr.ellipse([x-4,y-4,x+4,y+4],fill=(200,120,0))
        dr.text((x+6,y),f"{a['number']} {a['street']}",fill=(140,80,0))
    for p in p1b[ref]['keyPlaces'][:8]:
        if abs(p['dxM'])>700 or abs(p['dyM'])>700: continue
        x,y=px((p['dxM'],p['dyM'])); dr.ellipse([x-4,y-4,x+4,y+4],fill=(0,150,0))
        dr.text((x+6,y+10),p['name'],fill=(0,110,0))
    x,y=px((0,0)); dr.ellipse([x-7,y-7,x+7,y+7],fill=(220,0,0)); dr.text((x+9,y-7),'NRHP pt',fill=(220,0,0))
    dr.text((10,10),f"{ref} {q['name']}  extent {round(maxx-minx)}x{round(maxy-miny)}m  N up",fill=(0,0,0))
    img.save(Path(__file__).parent/'pages'/f'{ref}-candidates.png')
    print(ref,'map',round(maxx-minx),round(maxy-miny))
