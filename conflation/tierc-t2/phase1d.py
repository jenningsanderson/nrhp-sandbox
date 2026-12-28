# Corrected-center envelopes: Crail museum coords (visitmt 45.2698454,-111.2962803,
# 2110 Spotted Elk; queue point 1.9km W) + Spanish Creek GNIS historical school
# (45.49863,-111.31662; queue 1.45km SW). +1km, latest Overture from phase1.
import json,sys,re,glob
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(ROOT/'pipeline'))
import overture_reader as ov
from shapely.geometry import Point,mapping
from shapely.ops import transform as st
from pyproj import Transformer
TO=Transformer.from_crs("EPSG:4326","EPSG:32612",always_xy=True); TW=Transformer.from_crs("EPSG:32612","EPSG:4326",always_xy=True)
release=json.load(open(Path(__file__).with_name('phase1.json')))['release']
claimed={}
for f in glob.glob(str(ROOT/'models/montana/*/index.yaml')):
 for m in re.finditer(r"^  ([0-9a-f]{8}-[0-9a-f-]{27}):\n    gersId:",open(f).read(),re.M): claimed[m.group(1)]=f.split('/')[-2]
centers={'82003167-corrected':(-111.2962803,45.2698454,'Historic Crail Ranch museum coords visitmt/BSCO 2110 Spotted Elk'),
 '81000358-gnis':(-111.31662,45.49863,'GNIS Spanish Creek School (historical) via topoquest')}
out={'release':release,'records':{}}
for key,(lon,lat,note) in centers.items():
 cx,cy=TO.transform(lon,lat)
 corners=[TW.transform(x,y) for x,y in [(cx-1000,cy-1000),(cx+1000,cy-1000),(cx+1000,cy+1000),(cx-1000,cy+1000)]]
 bbox=(min(c[0] for c in corners),min(c[1] for c in corners),max(c[0] for c in corners),max(c[1] for c in corners))
 rows,_=ov.read_overture_type(release,"buildings","building",bbox,["id","names","sources","height","num_floors","subtype","class","roof_shape","geometry","bbox"])
 addr,_=ov.read_overture_type(release,"addresses","address",bbox,["id","number","street","geometry","bbox"])
 places,_=ov.read_overture_type(release,"places","place",bbox,["id","names","categories","addresses","geometry","bbox"])
 A=[(a,st(TO.transform,ov.geom_from_row(a))) for a in addr if ov.geom_from_row(a)]
 P=[(p,st(TO.transform,ov.geom_from_row(p))) for p in places if ov.geom_from_row(p)]
 pu=st(TO.transform,Point(lon,lat)); cands=[]
 for row in rows:
  g=ov.geom_from_row(row)
  if g is None: continue
  gu=st(TO.transform,g); d=pu.distance(gu)
  if d>1000: continue
  na=[{'number':a.get('number'),'street':a.get('street'),'distM':round(gu.distance(ag),1),'inside':bool(gu.contains(ag))} for a,ag in A if gu.distance(ag)<=30]
  np_=[{'name':ov.primary_name(p),'distM':round(gu.distance(pg),1),'inside':bool(gu.contains(pg))} for p,pg in P if gu.distance(pg)<=30]
  cands.append({'gers':row['id'],'distanceM':round(d,1),'areaM2':round(gu.area,1),'widthM':round(gu.bounds[2]-gu.bounds[0],1),
   'depthM':round(gu.bounds[3]-gu.bounds[1],1),'centroidOffsetM':[round(gu.centroid.x-cx),round(gu.centroid.y-cy)],
   'height':row.get('height'),'name':ov.primary_name(row),'sources':ov.source_summary(row),'geometry':mapping(g),
   'centroid':[g.centroid.x,g.centroid.y],'alreadyInIndexCounty':claimed.get(row['id']),
   'nearAddresses':sorted(na,key=lambda x:x['distM'])[:6],'nearPlaces':sorted(np_,key=lambda x:x['distM'])[:6]})
 cands.sort(key=lambda c:c['distanceM'])
 out['records'][key]={'center':[lon,lat],'centerNote':note,'envelope1km':bbox,'buildingsFetched':len(rows),'candidates':cands,
  'allPlaces':[{'name':ov.primary_name(p),'lonlat':[ov.geom_from_row(p).x,ov.geom_from_row(p).y]} for p in places if ov.geom_from_row(p)]}
 print(key,note,'buildings',len(rows),'within1km',len(cands),flush=True)
 for c in cands[:12]: print(' ',c['gers'][:8],'d',c['distanceM'],'area',c['areaM2'],c['widthM'],'x',c['depthM'],'off',c['centroidOffsetM'],'h',c['height'] and round(c['height'],1),'claimed',c['alreadyInIndexCounty'],'addr',[(a['number'],a['street'],a['inside']) for a in c['nearAddresses'][:2]],'places',[(p['name'],p['distM']) for p in c['nearPlaces'][:2]])
Path(__file__).with_name('phase1d.json').write_text(json.dumps(out,indent=1)); print('wrote phase1d')
