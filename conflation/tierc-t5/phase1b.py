import json, sys, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'pipeline'))
import overture_reader as ov
from shapely.geometry import Point, mapping
from shapely.ops import transform as shp_transform
from pyproj import Transformer
phase=json.load(open(Path(__file__).with_name('phase1.json')))
release=phase['release']; print('release',release)
KEYS={'80002404':['courthouse','franklin','chouteau'],
'08001383':['eagle'],
'89002347':['cold','springs','highway 12'],
'94001067':['bookman','jersey','first avenue','main'],
'05000279':['lapierre','tande'],
'93001146':['larsen','516','dagmar'],
'93001147':['thornwood']}
out={}
for ref,rec in phase['records'].items():
    q=rec['queue']; bbox=tuple(rec['envelope1km'])
    zone=12 if q['lon']<-108 else 13
    TO_UTM=Transformer.from_crs("EPSG:4326",f"EPSG:326{zone}",always_xy=True)
    pu=shp_transform(TO_UTM.transform,Point(q['lon'],q['lat']))
    cols=["id","names","sources","height","num_floors","subtype","class","roof_shape","geometry","bbox","version"]
    rows,_=ov.read_overture_type(release,"buildings","building",bbox,cols)
    addr,_=ov.read_overture_type(release,"addresses","address",bbox,["id","number","street","postcode","sources","geometry","bbox"])
    places,_=ov.read_overture_type(release,"places","place",bbox,["id","names","categories","addresses","sources","geometry","bbox"])
    def ug(g): return shp_transform(TO_UTM.transform,g)
    bl=[]
    for row in rows:
        g=ov.geom_from_row(row)
        if g is None: continue
        gu=ug(g); d=pu.distance(gu)
        bl.append({'gers':row['id'],'distM':round(d,1),'area':round(gu.area,1),
          'w':round(gu.bounds[2]-gu.bounds[0],1),'d':round(gu.bounds[3]-gu.bounds[1],1),
          'h':row.get('height'),'floors':row.get('num_floors'),'name':ov.primary_name(row),
          'src':[s.get('dataset') for s in ov.source_summary(row)],
          'centroid':[round(g.centroid.x,6),round(g.centroid.y,6)],'geometry':mapping(g),
          'dxM':round(gu.centroid.x-pu.x,1),'dyM':round(gu.centroid.y-pu.y,1)})
    bl.sort(key=lambda x:x['distM'])
    keys=KEYS[ref]
    named=[b for b in bl if b['name'] and any(k in b['name'].lower() for k in keys)]
    addrs=[]
    for row in addr:
        g=ov.geom_from_row(row)
        if g is None: continue
        s=f"{row.get('number')} {row.get('street')}".lower()
        if any(k in s for k in keys):
            gu=ug(g); addrs.append({'number':row.get('number'),'street':row.get('street'),
              'distM':round(pu.distance(gu),1),'lonlat':[round(g.x,6),round(g.y,6)],
              'dxM':round(gu.x-pu.x,1),'dyM':round(gu.y-pu.y,1)})
    addrs.sort(key=lambda x:x['distM'])
    pls=[]
    for row in places:
        g=ov.geom_from_row(row); nm=ov.primary_name(row)
        if g is None or not nm: continue
        if any(k in nm.lower() for k in keys) or any(k in str(row.get('addresses')).lower() for k in keys):
            gu=ug(g); pls.append({'name':nm,'addresses':row.get('addresses'),'distM':round(pu.distance(gu),1),
              'lonlat':[round(g.x,6),round(g.y,6)],'dxM':round(gu.x-pu.x,1),'dyM':round(gu.y-pu.y,1)})
    pls.sort(key=lambda x:x['distM'])
    out[ref]={'buildings':bl[:25],'namedBuildings':named,'keyAddresses':addrs[:25],'keyPlaces':pls[:25],
              'totalBuildings':len(bl)}
    print(f"\n{ref} {q['name']} totalB {len(bl)}")
    for b in bl[:12]: print(' B',b['gers'][:8],b['distM'],'dxdy',b['dxM'],b['dyM'],'area',b['area'],b['w'],'x',b['d'],'h',b['h'],'name',b['name'],b['src'])
    for b in named: print(' NAMED',b['gers'][:8],b['distM'],b['area'],b['w'],'x',b['d'],b['name'])
    for a in addrs[:12]: print(' ADDR',a)
    for p in pls[:12]: print(' PLACE',p)
Path(__file__).with_name('phase1b.json').write_text(json.dumps(out,indent=1))
print('wrote phase1b.json')
