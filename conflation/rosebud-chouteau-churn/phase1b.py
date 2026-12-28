import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(ROOT/'pipeline'))
import overture_reader as ov
from shapely.geometry import Point,mapping
from shapely.ops import transform as st
from pyproj import Transformer
TO=Transformer.from_crs("EPSG:4326","EPSG:32612",always_xy=True)
phase=json.load(open(Path(__file__).with_name('phase1.json'))); release=phase['release']
cols=["id","names","sources","height","num_floors","subtype","class","roof_shape","geometry","bbox","version"]
out={}
for ref,rec in phase['records'].items():
    bbox=tuple(rec['envelope1km']); q=rec['queue']
    rows,_=ov.read_overture_type(release,"buildings","building",bbox,cols)
    addr,_=ov.read_overture_type(release,"addresses","address",bbox,["id","number","street","geometry","bbox"])
    places,_=ov.read_overture_type(release,"places","place",bbox,["id","names","categories","addresses","geometry","bbox"])
    pu=st(TO.transform,Point(q['lon'],q['lat']))
    bs=[]
    for row in rows:
        g=ov.geom_from_row(row)
        if g is None: continue
        gu=st(TO.transform,g); c=g.centroid
        bs.append({'gers':row['id'],'distM':round(pu.distance(gu),1),'area':round(gu.area,1),
          'w':round(gu.bounds[2]-gu.bounds[0],1),'d':round(gu.bounds[3]-gu.bounds[1],1),
          'h':row.get('height'),'floors':row.get('num_floors'),'name':ov.primary_name(row),
          'src':[s.get('dataset') for s in ov.source_summary(row)],'centroid':[round(c.x,6),round(c.y,6)],'geometry':mapping(g)})
    addrs=[]
    for row in addr:
        g=ov.geom_from_row(row)
        if g is None: continue
        addrs.append({'number':row.get('number'),'street':row.get('street'),'lonlat':[g.x,g.y],
                      'distM':round(pu.distance(st(TO.transform,g)),1)})
    pls=[]
    for row in places:
        g=ov.geom_from_row(row)
        if g is None: continue
        pls.append({'name':ov.primary_name(row),'addresses':row.get('addresses'),'lonlat':[g.x,g.y],
                    'distM':round(pu.distance(st(TO.transform,g)),1)})
    out[ref]={'buildings':bs,'addresses':addrs,'places':pls}
    print('\n==',ref,q['name'],q['address'])
    print(' addr match street keywords:')
    for a in sorted(addrs,key=lambda x:x['distM']):
        s=f"{a['number']} {a['street']}"
        if any(k in s.lower() for k in ['7th','front','second','15th','14th','3rd','lonetree']) and a['distM']<900:
            print('  ',s,a['distM'],a['lonlat'])
    print(' places keyword:')
    for p in pls:
        if p['name'] and any(k in p['name'].lower() for k in ['grand','union','hotel','engine','fire','school','locomotive','pump','water','lonetree','museum']):
            print('  ',p)
    print(' large buildings >300m2 within 700m:')
    for b in sorted([b for b in bs if b['area']>300 and b['distM']<700],key=lambda x:x['distM'])[:15]:
        print('  ',b['gers'][:8],b['distM'],b['area'],b['w'],'x',b['d'],'h',b['h'],b['name'],b['centroid'])
Path(__file__).with_name('phase1b.json').write_text(json.dumps(out))
print('wrote phase1b')
