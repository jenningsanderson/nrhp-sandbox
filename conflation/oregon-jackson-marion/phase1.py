import json,sys,re,glob,math
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'pipeline'))
import overture_reader as ov
from shapely.geometry import Point,mapping
from shapely.strtree import STRtree
from shapely.ops import transform as shp_transform
from pyproj import Transformer
TO_UTM=Transformer.from_crs("EPSG:4326","EPSG:32610",always_xy=True)
TO_WGS=Transformer.from_crs("EPSG:32610","EPSG:4326",always_xy=True)
def ug(g): return shp_transform(TO_UTM.transform,g)

targets=[]
for county in ('jackson','marion'):
    d=yaml.safe_load(open(ROOT/f'models/oregon/{county}/index.yaml'))
    for gid,e in d['models'].items():
        if e.get('status')!='held': continue
        n=e['metadata']['nrhp']; prov=e['metadata'].get('provenance') or {}
        targets.append(dict(county=county,refs=e['nrhpRefs'],ref=e['nrhpRefs'][0],oldGers=gid,
            name=n.get('name'),address=n.get('address'),city=n.get('city'),lon=n['point'][0],lat=n['point'][1],
            heldReason=e.get('heldReason'),evidence=(prov.get('evidence') or [None])[0],
            eave=(e['metadata'].get('model') or {}).get('eaveHeightM'),total=(e['metadata'].get('model') or {}).get('totalHeightM'),
            script=(e['metadata'].get('bestModel') or {}).get('script')))
print('held targets',len(targets),{c:sum(t['county']==c for t in targets) for c in ('jackson','marion')})
# claimed GERS across oregon
claimed={}
for f in glob.glob(str(ROOT/'models/oregon/*/index.yaml')):
    county=f.split('/')[-2]; txt=open(f).read()
    for m in re.finditer(r"^  ([0-9a-f]{8}-[0-9a-f-]{27}):\n    gersId:",txt,re.M):
        claimed[m.group(1)]=county
print('claimed oregon GERS',len(claimed))
# cluster targets <1800m apart (chain) -> union of +1km envelopes fetched once
for t in targets: t['_xy']=TO_UTM.transform(t['lon'],t['lat'])
clusters=[]; seen=set()
for i,t in enumerate(targets):
    if i in seen: continue
    stack=[i]; comp=[]
    while stack:
        j=stack.pop()
        if j in seen: continue
        seen.add(j); comp.append(j)
        for k,u in enumerate(targets):
            if k not in seen and math.dist(targets[j]['_xy'],u['_xy'])<1800: stack.append(k)
    clusters.append(comp)
print('clusters',[len(c) for c in clusters])
release=ov.overture_latest_release(); print('latest via STAC',release,flush=True)
cols=["id","names","sources","height","num_floors","subtype","class","facade_color","facade_material","roof_material","roof_shape","roof_height","has_parts","geometry","bbox","version"]
out={'release':release,'expansionM':1000,'crs':'WGS84 envelope, metric EPSG:32610',
 'note':'Oregon Jackson+Marion held rematch: per-target NRHP point +1km envelopes; overlapping envelopes union-fetched per cluster (superset), candidates computed per target','records':{}}
for ci,comp in enumerate(clusters):
    xs=[targets[j]['_xy'][0] for j in comp]; ys=[targets[j]['_xy'][1] for j in comp]
    corners=[TO_WGS.transform(x,y) for x,y in [(min(xs)-1000,min(ys)-1000),(max(xs)+1000,min(ys)-1000),(max(xs)+1000,max(ys)+1000),(min(xs)-1000,max(ys)+1000)]]
    bbox=(min(c[0] for c in corners),min(c[1] for c in corners),max(c[0] for c in corners),max(c[1] for c in corners))
    rows,prov=ov.read_overture_type(release,"buildings","building",bbox,cols)
    addr,aprov=ov.read_overture_type(release,"addresses","address",bbox,["id","number","street","unit","postcode","address_levels","sources","geometry","bbox"])
    places,pprov=ov.read_overture_type(release,"places","place",bbox,["id","names","categories","addresses","sources","geometry","bbox"])
    print('cluster',ci,[targets[j]['ref'] for j in comp],'buildings',len(rows),'addr',len(addr),'places',len(places),flush=True)
    B=[];A=[];P=[]
    for row in rows:
        g=ov.geom_from_row(row)
        if g is not None: B.append((row,g,ug(g)))
    for row in addr:
        g=ov.geom_from_row(row)
        if g is not None: A.append((row,g,ug(g)))
    for row in places:
        g=ov.geom_from_row(row)
        if g is not None: P.append((row,g,ug(g)))
    Atree=STRtree([x[2] for x in A]); Ptree=STRtree([x[2] for x in P]); Btree=STRtree([x[2] for x in B])
    for j in comp:
        t=targets[j]; pu=Point(*t['_xy'])
        # per-target +1km envelope
        cs=[TO_WGS.transform(x,y) for x,y in [(t['_xy'][0]-1000,t['_xy'][1]-1000),(t['_xy'][0]+1000,t['_xy'][1]-1000),(t['_xy'][0]+1000,t['_xy'][1]+1000),(t['_xy'][0]-1000,t['_xy'][1]+1000)]]
        env=(min(c[0] for c in cs),min(c[1] for c in cs),max(c[0] for c in cs),max(c[1] for c in cs))
        cands=[]
        for bi in Btree.query(pu.buffer(600)):
            row,g,gu=B[bi]
            d=pu.distance(gu)
            if d>600: continue
            na=[{'number':A[ai][0].get('number'),'street':A[ai][0].get('street'),'distToFootprintM':round(gu.distance(A[ai][2]),1),'inside':bool(gu.contains(A[ai][2])),'lonlat':[A[ai][1].x,A[ai][1].y]} for ai in Atree.query(gu.buffer(30)) if gu.distance(A[ai][2])<=30]
            na.sort(key=lambda x:x['distToFootprintM'])
            np_=[{'name':ov.primary_name(P[pi][0]),'categories':P[pi][0].get('categories'),'addresses':P[pi][0].get('addresses'),'distToFootprintM':round(gu.distance(P[pi][2]),1),'inside':bool(gu.contains(P[pi][2]))} for pi in Ptree.query(gu.buffer(30)) if gu.distance(P[pi][2])<=30]
            np_.sort(key=lambda x:x['distToFootprintM'])
            # minimum rotated rectangle dims
            mrr=gu.minimum_rotated_rectangle; mc=list(mrr.exterior.coords)
            sides=sorted([math.dist(mc[i],mc[i+1]) for i in range(4)])
            cands.append({'gers':row['id'],'distanceM':round(d,2),'pointInside':bool(gu.contains(pu)),
              'areaM2':round(gu.area,1),'widthM':round(gu.bounds[2]-gu.bounds[0],2),'depthM':round(gu.bounds[3]-gu.bounds[1],2),
              'mrrM':[round(sides[0],1),round(sides[-1],1)],'npts':len(g.exterior.coords) if hasattr(g,'exterior') else None,
              'height':row.get('height'),'num_floors':row.get('num_floors'),'subtype':row.get('subtype'),'class':row.get('class'),
              'roof_shape':row.get('roof_shape'),'name':ov.primary_name(row),'sources':ov.source_summary(row),
              'geometry':mapping(g),'centroid':[g.centroid.x,g.centroid.y],
              'alreadyInIndexCounty':claimed.get(row['id']),'isOldGers':row['id']==t['oldGers'],
              'nearAddresses':na[:6],'nearPlaces':np_[:6]})
        cands.sort(key=lambda c:c['distanceM'])
        near_pt=sorted([{'number':A[ai][0].get('number'),'street':A[ai][0].get('street'),'distToNrhpM':round(pu.distance(A[ai][2]),1),'lonlat':[A[ai][1].x,A[ai][1].y]} for ai in Atree.query(pu.buffer(300)) if pu.distance(A[ai][2])<=300],key=lambda x:x['distToNrhpM'])
        near_pl=sorted([{'name':ov.primary_name(P[pi][0]),'categories':P[pi][0].get('categories'),'addresses':P[pi][0].get('addresses'),'distToNrhpM':round(pu.distance(P[pi][2]),1),'lonlat':[P[pi][1].x,P[pi][1].y]} for pi in Ptree.query(pu.buffer(300)) if pu.distance(P[pi][2])<=300],key=lambda x:x['distToNrhpM'])
        tt={k:v for k,v in t.items() if k!='_xy'}
        out['records'][t['ref']]={'target':tt,'envelope1km':env,'cluster':ci,'clusterBbox':bbox,
          'buildingsFetchedCluster':len(rows),'addressesFetchedCluster':len(addr),'placesFetchedCluster':len(places),
          'provenance':{k:prov.get(k) for k in ('part_files','row_groups_read','row_groups_total','bytes_transferred','http_requests')},
          'candidates':cands[:25],'nearAddressesToPoint':near_pt[:15],'nearPlacesToPoint':near_pl[:15]}
        print(' ',t['ref'],t['name'],'|',t['heldReason'][:110])
        for c in cands[:6]:
            print('   ',c['gers'][:8],'d',c['distanceM'],'in',c['pointInside'],'area',c['areaM2'],'mrr',c['mrrM'],'h',c['height'],c['name'],'claimed',c['alreadyInIndexCounty'],'OLD' if c['isOldGers'] else '','addr',[(a['number'],a['street'],a['inside']) for a in c['nearAddresses'][:3]],'plc',[(p['name'],p['inside']) for p in c['nearPlaces'][:2]])
Path(__file__).with_name('phase1.json').write_text(json.dumps(out,indent=1))
print('wrote phase1.json',release,len(out['records']))
