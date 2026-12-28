import json, math
from PIL import Image, ImageDraw
phase=json.load(open('phase1.json'))
for ref,rec in phase['records'].items():
    q=rec['queue']; lon0,lat0=q['lon'],q['lat']
    def xy(lon,lat): return ((lon-lon0)*111320*math.cos(math.radians(lat0)),(lat-lat0)*110540)
    pts=[(0,0)]
    for c in rec['candidates']:
        g=c['geometry']; ring=g['coordinates'][0] if g['type']=='Polygon' else g['coordinates'][0][0]
        pts += [xy(p[0],p[1]) for p in ring]
    for a in rec['nearAddressesToPoint']: pts.append(xy(*a['lonlat']))
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    W,H=1100,900; pad=60
    sx=(W-2*pad)/max(50,max(xs)-min(xs)); sy=(H-2*pad)/max(50,max(ys)-min(ys)); s=min(sx,sy)
    def px(p): return (pad+(p[0]-min(xs))*s, H-pad-(p[1]-min(ys))*s)
    img=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(img)
    d.text((10,8),f"{ref} {q['name']} NRHP=red X, candidates labelled gers8 d area",fill='black')
    for i,c in enumerate(rec['candidates']):
        g=c['geometry']; rings=[g['coordinates'][0]] if g['type']=='Polygon' else [p[0] for p in g['coordinates']]
        for ring in rings:
            poly=[px(xy(p[0],p[1])) for p in ring]
            d.polygon(poly,outline='blue',fill=(200,220,255) if i<3 else (230,230,230))
        cx,cy=px(xy(*c['centroid']))
        d.text((cx+3,cy-6),f"{i}:{c['gers'][:8]} d{c['distanceM']:.0f} a{c['areaM2']:.0f} {c['name'] or ''}",fill='darkblue')
        for a in c['nearAddresses'][:2]:
            ax,ay=px(xy(*a['lonlat'])); d.ellipse([ax-3,ay-3,ax+3,ay+3],fill='green')
            d.text((ax+4,ay+4),f"{a['number']} {a['street']}",fill='darkgreen')
    x,y=px((0,0)); d.line([x-10,y-10,x+10,y+10],fill='red',width=3); d.line([x-10,y+10,x+10,y-10],fill='red',width=3)
    d.text((x+12,y),f"NRHP {lon0:.5f},{lat0:.5f}",fill='red')
    for pl in rec['nearPlacesToPoint'][:5]:
        ax,ay=px(xy(*pl['lonlat'])); d.ellipse([ax-5,ay-5,ax+5,ay+5],outline='purple',width=2)
        d.text((ax+7,ay-6),pl['name'] or '',fill='purple')
    img.save(f'pages/{ref}-candidates.png')
    print(ref,len(rec['candidates']))
