# Addresses/places join for ALL phase1b candidates (phase1 only joined <=300m).
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(ROOT/'pipeline'))
import overture_reader as ov
from shapely.geometry import shape
from shapely.ops import transform as st
from pyproj import Transformer
TO=Transformer.from_crs("EPSG:4326","EPSG:32612",always_xy=True)
b=json.load(open(Path(__file__).with_name('phase1b.json'))); release=b['release']
out={'release':release,'records':{}}
for key,rec in b['records'].items():
 if key.endswith('-utm'): continue
 bbox=tuple(rec['envelope1km'])
 addr,_=ov.read_overture_type(release,"addresses","address",bbox,["id","number","street","geometry","bbox"])
 places,_=ov.read_overture_type(release,"places","place",bbox,["id","names","categories","addresses","geometry","bbox"])
 A=[];P=[]
 for a in addr:
  g=ov.geom_from_row(a)
  if g: A.append((a,st(TO.transform,g)))
 for p in places:
  g=ov.geom_from_row(p)
  if g: P.append((p,st(TO.transform,g)))
 joins={}
 for c in rec['candidates']:
  if c['distanceM']>1000: continue
  gu=st(TO.transform,shape(c['geometry']))
  na=[{'number':a.get('number'),'street':a.get('street'),'distM':round(gu.distance(g),1),'inside':bool(gu.contains(g))} for a,g in A if gu.distance(g)<=30]
  np_=[{'name':ov.primary_name(p),'distM':round(gu.distance(g),1),'inside':bool(gu.contains(g))} for p,g in P if gu.distance(g)<=30]
  if na or np_: joins[c['gers']]={'nearAddresses':sorted(na,key=lambda x:x['distM'])[:6],'nearPlaces':sorted(np_,key=lambda x:x['distM'])[:6]}
 out['records'][key]={'addressesFetched':len(addr),'placesFetched':len(places),'joins':joins,
  'allAddresses':[{'number':a.get('number'),'street':a.get('street'),'lonlat':[g.x,g.y]} for a,g in [(a,ov.geom_from_row(a)) for a in addr] if g],
  'allPlaces':[{'name':ov.primary_name(p),'lonlat':[g.x,g.y]} for p,g in [(p,ov.geom_from_row(p)) for p in places] if g]}
 print(key,'addr',len(addr),'places',len(places),'joined cands',len(joins),flush=True)
 for c in rec['candidates'][:8]:
  j=joins.get(c['gers'],{}); print(' ',c['gers'][:8],c['distanceM'],c['areaM2'],[(x['number'],x['street'],x['distM'],x['inside']) for x in j.get('nearAddresses',[])[:3]],[(x['name'],x['distM'],x['inside']) for x in j.get('nearPlaces',[])[:3]])
Path(__file__).with_name('phase1c.json').write_text(json.dumps(out,indent=1)); print('wrote phase1c')
