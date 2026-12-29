#!/usr/bin/env python3
"""Oregon Multnomah held rematch tranche 2026-12-28 Phase 1.
Per-target NRHP point +1km envelope, latest Overture via STAC (buildings/
addresses/places range-read). No Overpass. Claimed (finished) GERS in any
Oregon county index excluded from reassignment (flagged, not chosen).
Targets: first feasible ~20 of 63 held = lobe-modelled merged +
orientation/address + merged-with-address-evidence houses/commercial.
Excluded this tranche: multi-building complexes/ensembles, fragments,
evidence-blocked (not digitized), campus/huge merged masses.
"""
import json, sys, re, glob
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'pipeline'))
import overture_reader as ov
ov.CACHE=Path(__file__).parent/'cache-overture'; ov.CACHE.mkdir(exist_ok=True)
from shapely.geometry import Point, mapping
from shapely.ops import transform as shp_transform
from shapely.strtree import STRtree
from pyproj import Transformer
TO_UTM=Transformer.from_crs("EPSG:4326","EPSG:32610",always_xy=True)
TO_WGS=Transformer.from_crs("EPSG:32610","EPSG:4326",always_xy=True)
def utm(g): return shp_transform(TO_UTM.transform,g)

TARGETS=[
 ('93000450','address/orientation'),('88001312','lobe-modelled'),('91000137','lobe-modelled'),
 ('89000084','lobe-modelled'),('91000145','lobe-modelled'),('91000148','lobe-modelled'),
 ('07001261','lobe-modelled'),('90000839','merged+address'),('90000287','merged+address'),
 ('87000886','merged+address'),('07000842','merged+address'),('02001484','merged+address'),
 ('07001377','merged+address'),('05000574','merged+address'),('78002312','merged+address'),
 ('100011447','merged+address'),('89001970','merged+address'),('80003359','merged+address'),
 ('00000801','merged+address'),('86003175','merged delineated-lobe')]
held={h['refs'][0]:h for h in json.load(open(Path(__file__).parent/'held63.json'))}
queue={q['ref']:q for q in json.load(open(ROOT/'conflation/oregon/queue.json'))['queue']}
# claimed finished GERS statewide (line parse, entry-level status)
claimed={}
for f in sorted(glob.glob(str(ROOT/'models/oregon/*/index.yaml'))):
    county=f.split('/')[-2]; cur=None; in_models=False
    for line in open(f):
        if line.startswith('models:'): in_models=True; continue
        if not in_models: continue
        m=re.match(r'^  ([0-9a-f-]{36}):\s*$',line)
        if m: cur=m.group(1); continue
        m=re.match(r'^    status:\s*(\S+)',line)
        if m and cur and m.group(1)=='finished': claimed[cur]=county
print('claimed finished GERS statewide',len(claimed))
release=ov.overture_latest_release(); print('latest via STAC',release,flush=True)
assert release>='2026-12-16.0', release
out={'release':release,'expansionM':1000,'crs':'WGS84 envelope, metric EPSG:32610',
 'note':'Multnomah held rematch: per-target +1km, claimed finished GERS excluded','records':{}}
cols=["id","names","sources","height","num_floors","subtype","class","facade_color","facade_material","roof_material","roof_shape","roof_height","has_parts","geometry","bbox","version"]
for ref,cat in TARGETS:
    h=held[ref]; q=queue[ref]
    lon,lat=(h['point'] or [q['lon'],q['lat']])
    cx,cy=TO_UTM.transform(lon,lat)
    corners=[TO_WGS.transform(x,y) for x,y in [(cx-1000,cy-1000),(cx+1000,cy-1000),(cx+1000,cy+1000),(cx-1000,cy+1000)]]
    bbox=(min(c[0] for c in corners),min(c[1] for c in corners),max(c[0] for c in corners),max(c[1] for c in corners))
    rows,prov=ov.read_overture_type(release,"buildings","building",bbox,cols)
    addr,aprov=ov.read_overture_type(release,"addresses","address",bbox,["id","number","street","unit","postcode","address_levels","sources","geometry","bbox"])
    places,pprov=ov.read_overture_type(release,"places","place",bbox,["id","names","categories","addresses","sources","geometry","bbox"])
    print(ref,h['name'],'buildings',len(rows),'addr',len(addr),'places',len(places),flush=True)
    B=[]; 
    for row in rows:
        g=ov.geom_from_row(row)
        if g is not None: B.append((row,g,utm(g)))
    A=[]
    for row in addr:
        g=ov.geom_from_row(row)
        if g is not None: A.append((row,g,utm(g)))
    P=[]
    for row in places:
        g=ov.geom_from_row(row)
        if g is not None: P.append((row,g,utm(g)))
    atree=STRtree([a[2] for a in A]) if A else None
    ptree=STRtree([p[2] for p in P]) if P else None
    pu=utm(Point(lon,lat))
    # exact address tokens from NRHP address: leading number + street words
    m=re.match(r'\s*(\d+)',h['address'] or '')
    num=m.group(1) if m else None
    street_words=[w.lower().strip('.') for w in re.findall(r"[A-Za-z]+",h['address'] or '') if len(w)>2 and w.lower() not in ('ave','st','blvd','rd','dr','pl','ln','terrace')]
    def addr_match(row):
        if not num or str(row.get('number'))!=num: return False
        s=(row.get('street') or '').lower()
        return any(w in s for w in street_words) if street_words else True
    exact_addr=[a for a in A if addr_match(a[0])]
    cands=[]
    for row,g,gu in B:
        d=pu.distance(gu)
        has_exact=any(gu.distance(a[2])<=30 for a in exact_addr)
        if d>300 and not has_exact and row['id']!=h['gers']: continue
        near_addr=[]
        if atree is not None:
            for i in atree.query(gu.buffer(30)):
                arow,ag,agu=A[int(i)]
                if gu.distance(agu)<=30:
                    near_addr.append({'number':arow.get('number'),'street':arow.get('street'),'distM':round(gu.distance(agu),1),'inside':bool(gu.contains(agu)),'exact':addr_match(arow)})
        near_addr.sort(key=lambda x:(not x['exact'],x['distM']))
        near_pl=[]
        if ptree is not None:
            for i in ptree.query(gu.buffer(30)):
                prow,pg,pgu=P[int(i)]
                if gu.distance(pgu)<=30:
                    near_pl.append({'name':ov.primary_name(prow),'addresses':prow.get('addresses'),'distM':round(gu.distance(pgu),1),'inside':bool(gu.contains(pgu))})
        near_pl.sort(key=lambda x:x['distM'])
        # rotated-rect dims via minimum_rotated_rectangle
        mrr=gu.minimum_rotated_rectangle; mc=list(mrr.exterior.coords)
        import math
        sides=sorted([math.hypot(mc[i+1][0]-mc[i][0],mc[i+1][1]-mc[i][1]) for i in range(4)])
        cands.append({'gers':row['id'],'distanceM':round(d,2),'pointInside':bool(gu.contains(pu)),
          'areaM2':round(gu.area,1),'boundsUTM':[round(v,1) for v in gu.bounds],
          'widthM':round(gu.bounds[2]-gu.bounds[0],2),'depthM':round(gu.bounds[3]-gu.bounds[1],2),
          'mrrShortM':round(sides[0],2),'mrrLongM':round(sides[-1],2),'nVertices':len(list(gu.exterior.coords)) if hasattr(gu,'exterior') else None,
          'height':row.get('height'),'num_floors':row.get('num_floors'),'subtype':row.get('subtype'),'class':row.get('class'),
          'roof_shape':row.get('roof_shape'),'name':ov.primary_name(row),'sources':ov.source_summary(row),
          'geometry':mapping(g),'centroid':[g.centroid.x,g.centroid.y],
          'claimedFinishedCounty':claimed.get(row['id']),'isOldGers':row['id']==h['gers'],
          'hasExactAddress':has_exact,'nearAddresses':near_addr[:8],'nearPlaces':near_pl[:5]})
    cands.sort(key=lambda c:(not c['hasExactAddress'],c['distanceM']))
    keep=cands[:25]
    if not any(c['isOldGers'] for c in keep):
        old=[c for c in cands if c['isOldGers']]
        if old: keep.append(old[0])
    out['records'][ref]={'category':cat,'held':h,'queue':{k:q.get(k) for k in ('ref','name','address','city','county','lon','lat','score','distanceM','evidence','nominationTextUrl','nominationPhotosUrl','nrhpUrl','certDate','contributingBuildings')},
      'nrhpPoint':[lon,lat],'envelope1km':bbox,'buildingsFetched':len(rows),'addressesFetched':len(addr),'placesFetched':len(places),
      'exactAddresses':[{'number':a[0].get('number'),'street':a[0].get('street'),'lonlat':[a[1].x,a[1].y],'distToNrhpM':round(pu.distance(a[2]),1)} for a in exact_addr],
      'candidates':keep}
    for c in keep[:10]:
        print(' ',c['gers'][:8],'d',c['distanceM'],'in',c['pointInside'],'area',c['areaM2'],c['mrrShortM'],'x',c['mrrLongM'],'h',c['height'],'fl',c['num_floors'],'name',c['name'],'old',c['isOldGers'],'claimed',c['claimedFinishedCounty'],'exact',c['hasExactAddress'],'addr',[(a['number'],a['street'],a['distM'],a['inside']) for a in c['nearAddresses'][:3]],'places',[(p['name'],p['distM']) for p in c['nearPlaces'][:2]])
    print(' exactAddr',out['records'][ref]['exactAddresses'][:5])
Path(__file__).with_name('phase1.json').write_text(json.dumps(out,indent=1))
print('wrote phase1.json',release)
