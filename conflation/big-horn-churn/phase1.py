import json, math, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'pipeline'))
import overture_reader as ov
from shapely.geometry import Point, shape, mapping
from shapely.ops import transform as shp_transform
from pyproj import Transformer
TO_UTM=Transformer.from_crs("EPSG:4326","EPSG:32613",always_xy=True)
TO_WGS=Transformer.from_crs("EPSG:32613","EPSG:4326",always_xy=True)
refs=['91000371','91000374','91000372','91000380','87001276']  # queue order
q={i['ref']:i for i in json.load(open(ROOT/'conflation/montana-review-queue.json'))['items']}
pts=[(q[r]['lon'],q[r]['lat']) for r in refs]
# envelope +1km in UTM13
utm=[TO_UTM.transform(x,y) for x,y in pts]
minx=min(p[0] for p in utm)-1000; maxx=max(p[0] for p in utm)+1000
miny=min(p[1] for p in utm)-1000; maxy=max(p[1] for p in utm)+1000
corners=[TO_WGS.transform(x,y) for x,y in [(minx,miny),(maxx,miny),(maxx,maxy),(minx,maxy)]]
bbox=(min(c[0] for c in corners),min(c[1] for c in corners),max(c[0] for c in corners),max(c[1] for c in corners))
print('envelope+1km bbox',bbox)
release=ov.overture_latest_release(); print('latest',release)
cols=["id","names","sources","height","num_floors","subtype","class","facade_color","facade_material","roof_material","roof_shape","roof_color","roof_height","geometry","bbox","version"]
rows,prov=ov.read_overture_type(release,"buildings","building",bbox,cols)
print('buildings',len(rows),'prov',{k:prov.get(k) for k in ('row_groups_read','row_groups_total','bytes_transferred','http_requests')})
addr,aprov=ov.read_overture_type(release,"addresses","address",bbox,["id","number","street","unit","postcode","address_levels","sources","geometry","bbox"])
print('addresses',len(addr),'prov',{k:aprov.get(k) for k in ('row_groups_read','bytes_transferred')})
# index GERS already claimed
import yaml
idx=yaml.safe_load(open(ROOT/'models/montana/big_horn/index.yaml'))
claimed={g:e['nrhpRefs'] for g,e in idx['models'].items()}
def utm_geom(g): return shp_transform(TO_UTM.transform,g)
buildings=[]
for row in rows:
    g=ov.geom_from_row(row)
    if g is None: continue
    buildings.append((row,g,utm_geom(g)))
addresses=[]
for row in addr:
    g=ov.geom_from_row(row)
    if g is None: continue
    addresses.append((row,g,utm_geom(g)))
out={'release':release,'bbox':bbox,'expansionM':1000,'crs':'WGS84 envelope, metric EPSG:32613','buildingsFetched':len(rows),'addressesFetched':len(addr),
 'provenance':{k:prov.get(k) for k in ('part_files','row_groups_read','row_groups_total','bytes_transferred','http_requests')},
 'addressProvenance':{k:aprov.get(k) for k in ('part_files','row_groups_read','bytes_transferred')},'records':{}}
for r in refs:
    i=q[r]; p=Point(i['lon'],i['lat']); pu=utm_geom(p)
    cands=[]
    for row,g,gu in buildings:
        d=pu.distance(gu)
        if d>120: continue
        # nearest addresses inside / within 30m of footprint
        near_addr=[]
        for arow,ag,agu in addresses:
            if gu.distance(agu)<=30:
                near_addr.append({'number':arow.get('number'),'street':arow.get('street'),'distToFootprintM':round(gu.distance(agu),1),'inside':bool(gu.contains(agu)),'lonlat':[ag.x,ag.y]})
        near_addr.sort(key=lambda x:x['distToFootprintM'])
        cands.append({'gers':row['id'],'distanceM':round(d,2),'pointInside':bool(gu.contains(pu)),
          'areaM2':round(gu.area,1),'boundsUTM':[round(v,1) for v in gu.bounds],
          'widthM':round(gu.bounds[2]-gu.bounds[0],2),'depthM':round(gu.bounds[3]-gu.bounds[1],2),
          'height':row.get('height'),'num_floors':row.get('num_floors'),'subtype':row.get('subtype'),'class':row.get('class'),
          'roof_shape':row.get('roof_shape'),'facade_material':row.get('facade_material'),'facade_color':row.get('facade_color'),
          'names':row.get('names'),'sources':ov.source_summary(row),'geometry':mapping(g),
          'centroid':[g.centroid.x,g.centroid.y],'alreadyInIndex':claimed.get(row['id']),'nearAddresses':near_addr[:6]})
    cands.sort(key=lambda c:c['distanceM'])
    # addresses near NRHP point (exact address check)
    near_pt=[]
    for arow,ag,agu in addresses:
        d=pu.distance(agu)
        if d<=200: near_pt.append({'number':arow.get('number'),'street':arow.get('street'),'distToNrhpM':round(d,1),'lonlat':[ag.x,ag.y]})
    near_pt.sort(key=lambda x:x['distToNrhpM'])
    out['records'][r]={'queue':{k:i.get(k) for k in ('ref','name','address','city','county','lon','lat','tier','score','description','contributingBuildings','certDate','nominationTextUrl','nominationPhotosUrl','nrhpUrl')},
      'candidates':cands[:10],'nearAddressesToPoint':near_pt[:15]}
    print('\n',r,i['name'],i['address'])
    for c in cands[:6]: print(' ',c['gers'][:8],'d',c['distanceM'],'in',c['pointInside'],'area',c['areaM2'],c['widthM'],'x',c['depthM'],'h',c['height'],'src',[s.get('dataset') for s in c['sources']],'claimed',c['alreadyInIndex'],'addr',[(a['number'],a['street'],a['distToFootprintM'],a['inside']) for a in c['nearAddresses'][:3]])
    print(' addrNearPoint',[(a['number'],a['street'],a['distToNrhpM']) for a in near_pt[:8]])
Path(__file__).with_name('phase1.json').write_text(json.dumps(out,indent=1))
print('wrote phase1.json')
