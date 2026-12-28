import json,sys,re,glob
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).parent
sys.path.insert(0,str(ROOT/'pipeline'))
import overture_reader as ov
from shapely.geometry import Point,mapping
from shapely.strtree import STRtree
from shapely.ops import transform as st
from pyproj import Transformer
TO=Transformer.from_crs("EPSG:4326","EPSG:32610",always_xy=True)
BACK=Transformer.from_crs("EPSG:32610","EPSG:4326",always_xy=True)
def U(g): return st(TO.transform,g)
TARGETS=['82003722','90000832','75001580','93000456','74001675','14000180','93001502',
'91001558','98000206','06000662','83002159','83002158','79002088','79002087','72001083',
'87000344','83002180','87000334','87000335','87000408','100002598','87000333']
held={o['refs'][0]:o for o in json.load(open(HERE/'held45-full.json'))}
# claimed GERS all Oregon indexes (grep)
claimed={}
for f in glob.glob(str(ROOT/'models/oregon/*/index.yaml')):
 county=f.split('/')[-2]; txt=open(f).read()
 for m in re.finditer(r"^  ([0-9a-f]{8}-[0-9a-f-]{27}):\n    gersId:",txt,re.M): claimed[m.group(1)]=county
print('claimed',len(claimed),flush=True)
release=ov.overture_latest_release(); print('latest STAC',release,flush=True)
cols=["id","names","sources","height","num_floors","subtype","class","facade_color","facade_material","roof_material","roof_shape","roof_height","has_parts","geometry","bbox","version"]
out={'release':release,'expansionM':1000,'crs':'WGS84 envelope +1km per target; metric EPSG:32610','records':{}}
for ref in TARGETS:
 o=held[ref]; nr=o['nrhp']; pt=nr.get('point')
 if not pt:
  m=o['model'] or {}; pt=[m.get('lon'),m.get('lat')]
 lon,lat=pt; cx,cy=TO.transform(lon,lat)
 corners=[BACK.transform(x,y) for x,y in [(cx-1000,cy-1000),(cx+1000,cy-1000),(cx+1000,cy+1000),(cx-1000,cy+1000)]]
 bbox=(min(c[0] for c in corners),min(c[1] for c in corners),max(c[0] for c in corners),max(c[1] for c in corners))
 rows,prov=ov.read_overture_type(release,"buildings","building",bbox,cols)
 addr,_=ov.read_overture_type(release,"addresses","address",bbox,["id","number","street","unit","postcode","address_levels","sources","geometry","bbox"])
 places,_=ov.read_overture_type(release,"places","place",bbox,["id","names","categories","addresses","sources","geometry","bbox"])
 B=[];A=[];P=[]
 for r in rows:
  g=ov.geom_from_row(r)
  if g is not None: B.append((r,g,U(g)))
 for r in addr:
  g=ov.geom_from_row(r)
  if g is not None: A.append((r,g,U(g)))
 for r in places:
  g=ov.geom_from_row(r)
  if g is not None: P.append((r,g,U(g)))
 pu=U(Point(lon,lat))
 atree=STRtree([x[2] for x in A]) if A else None
 ptree=STRtree([x[2] for x in P]) if P else None
 # address number/street tokens
 addrstr=(nr.get('address') or '')
 num=re.match(r'\s*(\d+)',addrstr); num=num.group(1) if num else None
 cands=[]
 for r,g,gu in B:
  d=pu.distance(gu)
  if d>400 and not ov.primary_name(r): continue
  nearA=[{'number':A[i][0].get('number'),'street':A[i][0].get('street'),'distM':round(gu.distance(A[i][2]),1),'inside':bool(gu.contains(A[i][2]))} for i in (atree.query(gu.buffer(25)) if atree else []) if gu.distance(A[i][2])<=25]
  nearA.sort(key=lambda x:x['distM'])
  nearP=[{'name':ov.primary_name(P[i][0]),'categories':P[i][0].get('categories'),'addresses':P[i][0].get('addresses'),'distM':round(gu.distance(P[i][2]),1),'inside':bool(gu.contains(P[i][2]))} for i in (ptree.query(gu.buffer(25)) if ptree else []) if gu.distance(P[i][2])<=25]
  nearP.sort(key=lambda x:x['distM'])
  exact=bool(num and any(str(a['number'])==num for a in nearA))
  name=ov.primary_name(r)
  if d>400 and not exact and not name: continue
  if d>1000: continue
  cands.append({'gers':r['id'],'distanceM':round(d,1),'pointInside':bool(gu.contains(pu)),'areaM2':round(gu.area,1),
   'widthM':round(gu.bounds[2]-gu.bounds[0],1),'depthM':round(gu.bounds[3]-gu.bounds[1],1),'height':r.get('height'),'num_floors':r.get('num_floors'),
   'subtype':r.get('subtype'),'class':r.get('class'),'roof_shape':r.get('roof_shape'),'name':name,'sources':ov.source_summary(r),
   'geometry':mapping(g),'centroid':[g.centroid.x,g.centroid.y],'claimedCounty':claimed.get(r['id']),
   'isCurrentHeldGers':r['id']==o['key'],'exactAddressNear':exact,'nearAddresses':nearA[:5],'nearPlaces':nearP[:5],
   'nVertices':len(list(gu.exterior.coords)) if hasattr(gu,'exterior') else None})
 cands.sort(key=lambda c:c['distanceM'])
 nearPtA=sorted([{'number':ar.get('number'),'street':ar.get('street'),'distM':round(pu.distance(agu),1)} for ar,ag,agu in A if pu.distance(agu)<=250],key=lambda x:x['distM'])[:12]
 nearPtP=sorted([{'name':ov.primary_name(pr),'categories':pr.get('categories'),'addresses':pr.get('addresses'),'distM':round(pu.distance(pgu),1)} for pr,pg,pgu in P if pu.distance(pgu)<=250],key=lambda x:x['distM'])[:12]
 out['records'][ref]={'county':o['county'],'name':nr.get('name'),'address':nr.get('address'),'city':nr.get('city'),'lon':lon,'lat':lat,
  'heldReason':o['heldReason'],'currentGers':o['key'],'refs':o['refs'],'envelope1km':bbox,
  'buildingsFetched':len(rows),'addressesFetched':len(addr),'placesFetched':len(places),
  'candidates':cands[:40],'nearAddressesToPoint':nearPtA,'nearPlacesToPoint':nearPtP}
 print(ref,o['county'],nr.get('name'),'bldg',len(rows),'addr',len(addr),'places',len(places),'cands',len(cands),flush=True)
 for c in cands[:10]:
  print(' ',c['gers'][:8],'CUR' if c['isCurrentHeldGers'] else '','d',c['distanceM'],'in',c['pointInside'],'area',c['areaM2'],c['widthM'],'x',c['depthM'],'h',c['height'],'name',c['name'],'claimed',c['claimedCounty'],'exact',c['exactAddressNear'],'addr',[(a['number'],a['street'],a['distM'],a['inside']) for a in c['nearAddresses'][:3]],'plc',[(p['name'],p['distM']) for p in c['nearPlaces'][:3]],flush=True)
 print(' addrPt',[(a['number'],a['street'],a['distM']) for a in nearPtA[:6]],'plcPt',[(p['name'],p['distM']) for p in nearPtP[:6]],flush=True)
(HERE/'phase1.json').write_text(json.dumps(out,indent=1))
print('wrote phase1.json',release)
