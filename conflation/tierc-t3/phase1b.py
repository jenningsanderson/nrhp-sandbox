import json,sys,math
from pathlib import Path
ROOT=Path.cwd(); sys.path.insert(0,str(ROOT/'pipeline'))
import overture_reader as ov
from shapely.geometry import Point,mapping
from shapely.ops import transform as shp_transform
from pyproj import Transformer
TO_UTM=Transformer.from_crs("EPSG:4326","EPSG:32612",always_xy=True)
TO_WGS=Transformer.from_crs("EPSG:32612","EPSG:4326",always_xy=True)
def utm(g): return shp_transform(TO_UTM.transform,g)
phase=json.load(open('conflation/tierc-t3/phase1.json')); release=phase['release']
# ref: (lon,lat,note,address keywords)
targets={
 '80002425':None,'96000546':None,'80002426':None,'70000362':None,'70000363':None,
 '97000253':(-114.89012167719997,47.19500984560004,'corrected lon digit 108->114, River St Superior'),
 '85000994':None,'84002452':None,'74001096':None,'90000990':None,'100002041':None}
out={'release':release,'records':{}}
cols=["id","names","sources","height","num_floors","subtype","class","roof_shape","geometry","bbox","version"]
for ref,corr in targets.items():
    q=phase['records'][ref]['queue']; lon,lat=(corr[0],corr[1]) if corr else (q['lon'],q['lat'])
    cx,cy=TO_UTM.transform(lon,lat)
    corners=[TO_WGS.transform(x,y) for x,y in [(cx-1000,cy-1000),(cx+1000,cy-1000),(cx+1000,cy+1000),(cx-1000,cy+1000)]]
    bbox=(min(c[0] for c in corners),min(c[1] for c in corners),max(c[0] for c in corners),max(c[1] for c in corners))
    rows,prov=ov.read_overture_type(release,"buildings","building",bbox,cols)
    addr,_=ov.read_overture_type(release,"addresses","address",bbox,["id","number","street","geometry","bbox"])
    places,_=ov.read_overture_type(release,"places","place",bbox,["id","names","categories","addresses","geometry","bbox"])
    pu=utm(Point(lon,lat)); blist=[]
    addrs=[]
    for row in addr:
        g=ov.geom_from_row(row)
        if g: addrs.append((row,g,utm(g)))
    for row in rows:
        g=ov.geom_from_row(row)
        if not g: continue
        gu=utm(g); d=pu.distance(gu)
        if d>700: continue
        near=[{'number':a[0].get('number'),'street':a[0].get('street'),'dist':round(gu.distance(a[2]),1),'inside':bool(gu.contains(a[2]))} for a in addrs if gu.distance(a[2])<=25]
        near.sort(key=lambda x:x['dist'])
        blist.append({'gers':row['id'],'distanceM':round(d,1),'areaM2':round(gu.area,1),
          'widthM':round(gu.bounds[2]-gu.bounds[0],1),'depthM':round(gu.bounds[3]-gu.bounds[1],1),
          'centroidOffsetM':[round(gu.centroid.x-pu.x),round(gu.centroid.y-pu.y)],
          'height':row.get('height'),'name':ov.primary_name(row),'sources':ov.source_summary(row),
          'geometry':mapping(g),'centroid':[g.centroid.x,g.centroid.y],'nearAddresses':near[:4]})
    blist.sort(key=lambda c:c['distanceM'])
    # keyword addresses/places in whole envelope
    kw=['Marshall','Mullan','River','5185','Superior','School','Deaf','Asylum','Boulder','Ricketts','Remount','Ninemile','Fort Owen','Mission','Cook','Flynn','Miners','Granite','Bull River','Double Arrow']
    kaddr=[{'number':r.get('number'),'street':r.get('street'),'lonlat':[g.x,g.y],'distM':round(pu.distance(gu))} for r,g,gu in addrs if any(k.lower() in f"{r.get('number')} {r.get('street')}".lower() for k in kw)]
    kplaces=[]
    for row in places:
        g=ov.geom_from_row(row)
        if not g: continue
        nm=ov.primary_name(row) or ''
        if any(k.lower() in nm.lower() for k in kw):
            kplaces.append({'name':nm,'lonlat':[g.x,g.y],'distM':round(pu.distance(utm(g))),'addresses':row.get('addresses')})
    out['records'][ref]={'center':[lon,lat],'correction':corr[2] if corr else None,'envelope1km':bbox,
      'buildingsFetched':len(rows),'buildingsWithin700':blist,'keywordAddresses':sorted(kaddr,key=lambda x:x['distM'])[:30],
      'keywordPlaces':sorted(kplaces,key=lambda x:x['distM'])[:30]}
    print(ref,q['name'],'center',lon,lat,'buildings',len(rows),'within700',len(blist),flush=True)
    for c in blist[:20]: print(' ',c['gers'][:8],'d',c['distanceM'],'a',c['areaM2'],c['widthM'],'x',c['depthM'],'off',c['centroidOffsetM'],'h',c['height'],'name',c['name'],'addr',[(a['number'],a['street']) for a in c['nearAddresses'][:2]])
    print(' kwAddr',[(a['number'],a['street'],a['distM']) for a in out['records'][ref]['keywordAddresses'][:12]])
    print(' kwPlaces',[(p['name'],p['distM']) for p in out['records'][ref]['keywordPlaces'][:12]])
Path('conflation/tierc-t3/phase1b.json').write_text(json.dumps(out,indent=1))
print('wrote phase1b')
