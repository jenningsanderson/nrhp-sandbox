# Supplemental: ALL buildings in each +1km envelope (phase1 stored <=300m only;
# Hatchery/Spanish/UpperMadison had none <=300m) + Johnson House corrected-center
# envelope at nomination UTM 12/497420/5058750 (queue point 18.1km W, Churchill Rd).
import json,sys,re,glob,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(ROOT/'pipeline'))
import overture_reader as ov
from shapely.geometry import Point,mapping
from shapely.ops import transform as st
from pyproj import Transformer
TO=Transformer.from_crs("EPSG:4326","EPSG:32612",always_xy=True)
TW=Transformer.from_crs("EPSG:32612","EPSG:4326",always_xy=True)
phase=json.load(open(Path(__file__).with_name('phase1.json'))); release=phase['release']
print('release (from phase1 STAC)',release)
claimed={}
for f in glob.glob(str(ROOT/'models/montana/*/index.yaml')):
 txt=open(f).read()
 for m in re.finditer(r"^  ([0-9a-f]{8}-[0-9a-f-]{27}):\n    gersId:",txt,re.M): claimed[m.group(1)]=f.split('/')[-2]
centers={}
for r,rec in phase['records'].items(): centers[r]=(rec['queue']['lon'],rec['queue']['lat'],'queue point')
centers['87002321-utm']=(*TW.transform(497420,5058750),'nomination UTM 12/497420/5058750')
centers['83001063-utm']=(*TW.transform(501700,5060350),'nomination UTM 12/501700/5060350')
cols=["id","names","sources","height","num_floors","subtype","class","roof_shape","geometry","bbox"]
out={'release':release,'records':{}}
for key,(lon,lat,note) in centers.items():
 cx,cy=TO.transform(lon,lat)
 corners=[TW.transform(x,y) for x,y in [(cx-1000,cy-1000),(cx+1000,cy-1000),(cx+1000,cy+1000),(cx-1000,cy+1000)]]
 bbox=(min(c[0] for c in corners),min(c[1] for c in corners),max(c[0] for c in corners),max(c[1] for c in corners))
 rows,prov=ov.read_overture_type(release,"buildings","building",bbox,cols)
 extra={}
 if key.endswith('-utm'):
  addr,_=ov.read_overture_type(release,"addresses","address",bbox,["id","number","street","geometry","bbox"])
  places,_=ov.read_overture_type(release,"places","place",bbox,["id","names","categories","addresses","geometry","bbox"])
  extra={'addresses':[{'number':a.get('number'),'street':a.get('street'),'lonlat':[ov.geom_from_row(a).x,ov.geom_from_row(a).y]} for a in addr if ov.geom_from_row(a)],
         'places':[{'name':ov.primary_name(p),'addresses':p.get('addresses'),'lonlat':[ov.geom_from_row(p).x,ov.geom_from_row(p).y]} for p in places if ov.geom_from_row(p)]}
 pu=st(TO.transform,Point(lon,lat)); cands=[]
 for row in rows:
  g=ov.geom_from_row(row)
  if g is None: continue
  gu=st(TO.transform,g); d=pu.distance(gu)
  if d>1000: continue
  cands.append({'gers':row['id'],'distanceM':round(d,1),'areaM2':round(gu.area,1),
   'widthM':round(gu.bounds[2]-gu.bounds[0],1),'depthM':round(gu.bounds[3]-gu.bounds[1],1),
   'centroidOffsetM':[round(gu.centroid.x-cx),round(gu.centroid.y-cy)],
   'height':row.get('height'),'name':ov.primary_name(row),'sources':ov.source_summary(row),
   'geometry':mapping(g),'centroid':[g.centroid.x,g.centroid.y],'alreadyInIndexCounty':claimed.get(row['id'])})
 cands.sort(key=lambda c:c['distanceM'])
 out['records'][key]={'center':[lon,lat],'centerNote':note,'envelope1km':bbox,'buildingsFetched':len(rows),'candidates':cands,**extra}
 print(key,note,'buildings',len(rows),'within1km',len(cands),flush=True)
 for c in cands[:10]: print(' ',c['gers'][:8],'d',c['distanceM'],'area',c['areaM2'],c['widthM'],'x',c['depthM'],'off',c['centroidOffsetM'],'h',c['height'],'name',c['name'],'claimed',c['alreadyInIndexCounty'])
 if extra:
  # addresses near center
  aa=sorted(extra['addresses'],key=lambda a: math.hypot(*[ (TO.transform(*a['lonlat'])[i]-[cx,cy][i]) for i in (0,1)]))[:12]
  print(' addrNear',[(a['number'],a['street']) for a in aa])
Path(__file__).with_name('phase1b.json').write_text(json.dumps(out,indent=1))
print('wrote phase1b.json')
