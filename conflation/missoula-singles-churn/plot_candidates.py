import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(ROOT/'pipeline'))
import overture_reader as ov
from shapely.geometry import Point
from shapely.ops import transform
from pyproj import Transformer
from PIL import Image,ImageDraw
T=Transformer.from_crs("EPSG:4326","EPSG:32612",always_xy=True)
def utm(g): return transform(T.transform,g)
phase=json.load(open(Path(__file__).with_name('phase1.json'))); release=phase['release']
refs=['00001522','94000140','86002787','82003173','97000974','94000865','11000951','91000422','86000584','11000701']
cols=["id","names","sources","height","geometry","bbox"]
for ref in refs:
 rec=phase['records'][ref]; q=rec['queue']; bbox=tuple(rec['envelope1km'])
 rows,_=ov.read_overture_type(release,"buildings","building",bbox,cols)
 addr,_=ov.read_overture_type(release,"addresses","address",bbox,["id","number","street","geometry","bbox"])
 places,_=ov.read_overture_type(release,"places","place",bbox,["id","names","addresses","geometry","bbox"])
 pu=utm(Point(q['lon'],q['lat'])); R=260
 img=Image.new('RGB',(1100,1100),'white'); d=ImageDraw.Draw(img)
 def xy(x,y): return (550+(x-pu.x)*1100/(2*R),550-(y-pu.y)*1100/(2*R))
 for row in rows:
  g=ov.geom_from_row(row)
  if g is None: continue
  gu=utm(g)
  if pu.distance(gu)>R: continue
  polys=list(gu.geoms) if gu.geom_type=='MultiPolygon' else [gu]
  for poly in polys:
   pts=[xy(x,y) for x,y in poly.exterior.coords]
   d.polygon(pts,outline=(80,80,80),fill=(220,225,235))
  cx,cy=xy(gu.centroid.x,gu.centroid.y)
  d.text((cx-18,cy-6),row['id'][:8],fill=(0,0,160))
  nm=ov.primary_name(row)
  if nm: d.text((cx-18,cy+6),nm[:28],fill=(160,0,0))
 for row in addr:
  g=ov.geom_from_row(row)
  if g is None: continue
  gu=utm(g)
  if pu.distance(gu)>R: continue
  cx,cy=xy(gu.x,gu.y); d.ellipse([cx-3,cy-3,cx+3,cy+3],fill=(0,150,0))
  d.text((cx+4,cy-5),f"{row.get('number')} {row.get('street')}",fill=(0,110,0))
 for row in places:
  g=ov.geom_from_row(row)
  if g is None: continue
  gu=utm(g)
  if pu.distance(gu)>R: continue
  cx,cy=xy(gu.x,gu.y); d.ellipse([cx-4,cy-4,cx+4,cy+4],fill=(220,0,220))
  d.text((cx+5,cy+5),(ov.primary_name(row) or '')[:30],fill=(180,0,180))
 d.ellipse([544,544,556,556],fill=(255,0,0)); d.text((560,540),'NRHP '+ref,fill=(255,0,0))
 d.text((10,10),f"{ref} {q['name']} {q['address']} {q['city']} R={R}m N up",fill=(0,0,0))
 img.save(Path(__file__).parent/'pages'/f'{ref}-map.png'); print(ref,'saved')
