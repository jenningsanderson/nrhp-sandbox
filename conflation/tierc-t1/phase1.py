import json, sys, re, glob
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'pipeline'))
import overture_reader as ov
from shapely.geometry import Point, mapping
from shapely.ops import transform as shp_transform
from pyproj import Transformer
TO_UTM=Transformer.from_crs("EPSG:4326","EPSG:32612",always_xy=True)
TO_WGS=Transformer.from_crs("EPSG:32612","EPSG:4326",always_xy=True)
# Batch C screening set: 12 best Tier C by queue score/distance/address/name convergence,
# excl Rosebud/Chouteau/Missoula; final subset ~10 after latest-Overture check.
refs='88001096 08001014 96000661 99000777 86000353 86003701 98001527 100008041 98001365 88001092 88001099 88001094 88001098 86000342 99000778 86003692 86000365 08000334 08000335 99000776'.split()
# Queue lon for 86003692/86000365 is -108.x (eastern MT) though both are Glacier NP
# (Logging/Bowman Lake, Flathead); lat matches. Corrected lon = queue lon -6 deg
# pending nomination UTM verification recorded in README; both envelopes fetched,
# queue-point envelope would be empty prairie and prove nothing about the building.
CORRECTED={'86003692':(-114.12962424,48.74052961),'86000365':(-114.20159249,48.83092872)}
q={i['ref']:i for i in json.load(open(ROOT/'conflation/montana-review-queue.json'))['items']}
assert all(q[r]['county'] in ('Flathead','Glacier') for r in refs)
# claimed GERS + refs already in any Montana county index (grep, fast)
claimed={}
for f in glob.glob(str(ROOT/'models/montana/*/index.yaml')):
    county=f.split('/')[-2]
    txt=open(f).read()
    for m in re.finditer(r"^  ([0-9a-f]{8}-[0-9a-f-]{27}):\n    gersId:",txt,re.M):
        claimed[m.group(1)]=county
    for r in refs:
        if f"- '{r}'" in txt: print('WARN ref already in index',r,county)
print('claimed GERS in indexes',len(claimed))
release=ov.overture_latest_release(); print('latest via STAC',release,flush=True)
def utm_geom(g): return shp_transform(TO_UTM.transform,g)
out={'release':release,'expansionM':1000,'crs':'WGS84 envelope, metric EPSG:32612',
 'note':'TierC tranche1 Flathead+Glacier: per-target 1km envelopes (county precedent); 86003692/86000365 queue lon -108 corrected -6deg (see CORRECTED)','records':{}}
cols=["id","names","sources","height","num_floors","subtype","class","facade_color","facade_material","roof_material","roof_shape","roof_color","roof_height","has_parts","geometry","bbox","version"]
for r in refs:
    i=q[r]; lon,lat=CORRECTED.get(r,(i['lon'],i['lat'])); cx,cy=TO_UTM.transform(lon,lat)
    corners=[TO_WGS.transform(x,y) for x,y in [(cx-1000,cy-1000),(cx+1000,cy-1000),(cx+1000,cy+1000),(cx-1000,cy+1000)]]
    bbox=(min(c[0] for c in corners),min(c[1] for c in corners),max(c[0] for c in corners),max(c[1] for c in corners))
    rows,prov=ov.read_overture_type(release,"buildings","building",bbox,cols)
    addr,aprov=ov.read_overture_type(release,"addresses","address",bbox,["id","number","street","unit","postcode","address_levels","sources","geometry","bbox"])
    places,pprov=ov.read_overture_type(release,"places","place",bbox,["id","names","categories","addresses","sources","geometry","bbox"])
    print(r,i['name'],i['county'],'buildings',len(rows),'addresses',len(addr),'places',len(places),flush=True)
    buildings=[]; addresses=[]; place_pts=[]
    for row in rows:
        g=ov.geom_from_row(row)
        if g is not None: buildings.append((row,g,utm_geom(g)))
    for row in addr:
        g=ov.geom_from_row(row)
        if g is not None: addresses.append((row,g,utm_geom(g)))
    for row in places:
        g=ov.geom_from_row(row)
        if g is not None: place_pts.append((row,g,utm_geom(g)))
    p=Point(lon,lat); pu=utm_geom(p)
    cands=[]
    for row,g,gu in buildings:
        d=pu.distance(gu)
        if d>300: continue
        near_addr=[]
        for arow,ag,agu in addresses:
            if gu.distance(agu)<=30:
                near_addr.append({'number':arow.get('number'),'street':arow.get('street'),'distToFootprintM':round(gu.distance(agu),1),'inside':bool(gu.contains(agu)),'lonlat':[ag.x,ag.y]})
        near_addr.sort(key=lambda x:x['distToFootprintM'])
        near_places=[]
        for prow,pg,pgu in place_pts:
            if gu.distance(pgu)<=30:
                near_places.append({'name':ov.primary_name(prow),'categories':prow.get('categories'),'addresses':prow.get('addresses'),'distToFootprintM':round(gu.distance(pgu),1),'inside':bool(gu.contains(pgu))})
        near_places.sort(key=lambda x:x['distToFootprintM'])
        cands.append({'gers':row['id'],'distanceM':round(d,2),'pointInside':bool(gu.contains(pu)),
          'areaM2':round(gu.area,1),'boundsUTM':[round(v,1) for v in gu.bounds],
          'widthM':round(gu.bounds[2]-gu.bounds[0],2),'depthM':round(gu.bounds[3]-gu.bounds[1],2),
          'height':row.get('height'),'num_floors':row.get('num_floors'),'subtype':row.get('subtype'),'class':row.get('class'),
          'roof_shape':row.get('roof_shape'),'roof_height':row.get('roof_height'),'facade_material':row.get('facade_material'),'facade_color':row.get('facade_color'),
          'names':row.get('names'),'name':ov.primary_name(row),'sources':ov.source_summary(row),'geometry':mapping(g),
          'centroid':[g.centroid.x,g.centroid.y],'alreadyInIndexCounty':claimed.get(row['id']),'nearAddresses':near_addr[:6],'nearPlaces':near_places[:6]})
    cands.sort(key=lambda c:c['distanceM'])
    near_pt=[]
    for arow,ag,agu in addresses:
        d=pu.distance(agu)
        if d<=300: near_pt.append({'number':arow.get('number'),'street':arow.get('street'),'distToNrhpM':round(d,1),'lonlat':[ag.x,ag.y]})
    near_pt.sort(key=lambda x:x['distToNrhpM'])
    near_places_pt=[]
    for prow,pg,pgu in place_pts:
        d=pu.distance(pgu)
        if d<=300: near_places_pt.append({'name':ov.primary_name(prow),'categories':prow.get('categories'),'addresses':prow.get('addresses'),'distToNrhpM':round(d,1),'lonlat':[pg.x,pg.y]})
    near_places_pt.sort(key=lambda x:x['distToNrhpM'])
    out['records'][r]={'queue':{k:i.get(k) for k in ('ref','name','address','city','county','lon','lat','tier','score','description','contributingBuildings','certDate','nominationTextUrl','nominationPhotosUrl','nrhpUrl','resourceType')},
      'envelope1km':bbox,'buildingsFetched':len(rows),'addressesFetched':len(addr),'placesFetched':len(places),
      'provenance':{k:prov.get(k) for k in ('part_files','row_groups_read','row_groups_total','bytes_transferred','http_requests')},
      'usedLonLat':[lon,lat],'queueLonLat':[i['lon'],i['lat']],'candidates':cands[:12],'nearAddressesToPoint':near_pt[:15],'nearPlacesToPoint':near_places_pt[:15]}
    for c in cands[:8]: print(' ',c['gers'][:8],'d',c['distanceM'],'in',c['pointInside'],'area',c['areaM2'],c['widthM'],'x',c['depthM'],'h',c['height'],'name',c['name'],'src',[s.get('dataset') for s in c['sources']],'claimed',c['alreadyInIndexCounty'],'addr',[(a['number'],a['street'],a['distToFootprintM'],a['inside']) for a in c['nearAddresses'][:3]],'places',[(pl['name'],pl['distToFootprintM'],pl['inside']) for pl in c['nearPlaces'][:3]])
    print(' addrNearPoint',[(a['number'],a['street'],a['distToNrhpM']) for a in near_pt[:8]])
    print(' placesNearPoint',[(pl['name'],pl['distToNrhpM']) for pl in near_places_pt[:8]])
Path(__file__).with_name('phase1.json').write_text(json.dumps(out,indent=1))
print('wrote phase1.json release',release)
