import json,sys,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(ROOT/'pipeline'))
import overture_reader as ov
from shapely.geometry import Point,mapping
from shapely.ops import transform as st
from pyproj import Transformer
TO=Transformer.from_crs("EPSG:4326","EPSG:32612",always_xy=True)
phase=json.load(open(Path(__file__).with_name('phase1.json'))); release=phase['release']
refs=['08001014','98001527','98001365','88001098','08000335','96000661','88001096','100008041']
out={}
cols=["id","names","sources","height","num_floors","subtype","class","roof_shape","geometry","bbox"]
for r in refs:
 rec=phase['records'][r]; bbox=tuple(rec['envelope1km']); lon,lat=rec['usedLonLat']
 pu=st(TO.transform,Point(lon,lat))
 rows,_=ov.read_overture_type(release,"buildings","building",bbox,cols)
 places,_=ov.read_overture_type(release,"places","place",bbox,["id","names","categories","addresses","geometry","bbox"])
 bs=[]
 for row in rows:
  g=ov.geom_from_row(row)
  if g is None: continue
  gu=st(TO.transform,g); c=gu.centroid
  bs.append({'gers':row['id'],'name':ov.primary_name(row),'distanceM':round(pu.distance(gu),1),
   'centroidOffsetM':[round(c.x-pu.x,1),round(c.y-pu.y,1)],'areaM2':round(gu.area,1),
   'widthM':round(gu.bounds[2]-gu.bounds[0],2),'depthM':round(gu.bounds[3]-gu.bounds[1],2),
   'height':row.get('height'),'sources':ov.source_summary(row),'geometry':mapping(g),'centroid':[g.centroid.x,g.centroid.y]})
 bs.sort(key=lambda x:x['distanceM'])
 ps=[]
 for row in places:
  g=ov.geom_from_row(row)
  if g is None: continue
  gu=st(TO.transform,g)
  ps.append({'name':ov.primary_name(row),'distanceM':round(pu.distance(gu),1),'lonlat':[g.x,g.y]})
 ps.sort(key=lambda x:x['distanceM'])
 out[r]={'buildings':bs,'places':ps[:20]}
 print(r,rec['queue']['name'],'buildings',len(bs))
 for b in bs[:25]: print(' ',b['gers'][:8],'d',b['distanceM'],'off',b['centroidOffsetM'],'area',b['areaM2'],b['widthM'],'x',b['depthM'],'name',b['name'])
 print(' places',[(p['name'],p['distanceM']) for p in ps[:10]])
Path(__file__).with_name('supplement.json').write_text(json.dumps(out,indent=1))
