import json, sys, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'pipeline'))
import overture_reader as ov
from shapely.geometry import Point, mapping
from shapely.ops import transform as shp_transform
from pyproj import Transformer
TO_UTM=Transformer.from_crs("EPSG:4326","EPSG:32612",always_xy=True)
phase=json.load(open(Path(__file__).with_name('phase1.json')))
release=phase['release']
# target address / place keywords per ref
KW={'11000701':['20075','19827','Carlton'],'86000584':['Paxson','Boy Scout'],
'00001522':['125','Commercial','Branscombe','Brewery'],'94000865':['140','Heltne'],
'97000501':['Ismay Jail','Jail'],'91000422':['405','Stoltz'],'94000140':['206','Wellman'],
'11000951':['Legion','Borden','Modern Hotel','308'],'97000974':['Museum','Methodist'],
'86002787':['Ringeling','423','421'],'82003173':['Connah'],'87002306':['Madison'],
'79001415':['Krohne']}
cols=["id","names","sources","height","num_floors","subtype","class","facade_color","facade_material","roof_material","roof_shape","roof_height","has_parts","geometry","bbox","version"]
out={}
for ref,rec in phase['records'].items():
    q=rec['queue']; bbox=tuple(rec['envelope1km'])
    rows,_=ov.read_overture_type(release,"buildings","building",bbox,cols)
    addr,_=ov.read_overture_type(release,"addresses","address",bbox,["id","number","street","unit","postcode","address_levels","sources","geometry","bbox"])
    places,_=ov.read_overture_type(release,"places","place",bbox,["id","names","categories","addresses","sources","geometry","bbox"])
    def utm(g): return shp_transform(TO_UTM.transform,g)
    pu=utm(Point(q['lon'],q['lat']))
    blist=[]
    for row in rows:
        g=ov.geom_from_row(row)
        if g is None: continue
        gu=utm(g); blist.append((row,g,gu))
    hits=[]
    # address/place keyword points -> containing/nearest building
    pts=[]
    for row in addr:
        s=f"{row.get('number')} {row.get('street')}"
        if any(k.lower() in s.lower() for k in KW[ref]):
            g=ov.geom_from_row(row)
            if g: pts.append(('addr',s,g,utm(g)))
    for row in places:
        s=ov.primary_name(row) or ''
        addrs=json.dumps(row.get('addresses') or '')
        if any(k.lower() in s.lower() or k.lower() in addrs.lower() for k in KW[ref]):
            g=ov.geom_from_row(row)
            if g: pts.append(('place',s+' | '+addrs[:120],g,utm(g)))
    seen={}
    for kind,s,g,gu in pts:
        cand=sorted(blist,key=lambda t: t[2].distance(gu))[:3]
        for row,bg,bgu in cand:
            d=bgu.distance(gu)
            if d>60: continue
            e=seen.setdefault(row['id'],{'gers':row['id'],'name':ov.primary_name(row),'areaM2':round(bgu.area,1),
              'widthM':round(bgu.bounds[2]-bgu.bounds[0],2),'depthM':round(bgu.bounds[3]-bgu.bounds[1],2),
              'height':row.get('height'),'distToNrhpM':round(pu.distance(bgu),1),'centroid':[bg.centroid.x,bg.centroid.y],
              'sources':ov.source_summary(row),'geometry':mapping(bg),'hits':[]})
            e['hits'].append({'kind':kind,'label':s,'distM':round(d,1),'inside':bool(bgu.contains(gu)),'lonlat':[g.x,g.y]})
    # largest within 300m + smallest within 200m (tiny jail/fort)
    near=[t for t in blist if pu.distance(t[2])<=300]
    largest=sorted(near,key=lambda t:-t[2].area)[:5]
    smallest=sorted([t for t in blist if pu.distance(t[2])<=250],key=lambda t:t[2].area)[:5]
    def fmt(t):
        row,g,gu=t
        return {'gers':row['id'],'name':ov.primary_name(row),'areaM2':round(gu.area,1),
          'widthM':round(gu.bounds[2]-gu.bounds[0],2),'depthM':round(gu.bounds[3]-gu.bounds[1],2),
          'height':row.get('height'),'distToNrhpM':round(pu.distance(gu),1),'centroid':[g.centroid.x,g.centroid.y],
          'sources':ov.source_summary(row),'geometry':mapping(g)}
    out[ref]={'keywordHits':sorted(seen.values(),key=lambda e:e['distToNrhpM']),
              'largest300':[fmt(t) for t in largest],'smallest250':[fmt(t) for t in smallest],
              'keywordPoints':[{'kind':k,'label':s,'lonlat':[g.x,g.y],'distToNrhpM':round(pu.distance(gu),1)} for k,s,g,gu in pts]}
    print(ref,q['name'])
    for e in out[ref]['keywordHits'][:8]:
        print('  HIT',e['gers'][:8],'dNrhp',e['distToNrhpM'],'area',e['areaM2'],e['widthM'],'x',e['depthM'],'h',e['height'],'name',e['name'],[(h['kind'],h['label'][:60],h['distM'],h['inside']) for h in e['hits'][:4]])
    print('  largest',[(e['gers'][:8],e['distToNrhpM'],e['areaM2'],e['name']) for e in out[ref]['largest300']])
    print('  smallest',[(e['gers'][:8],e['distToNrhpM'],e['areaM2']) for e in out[ref]['smallest250']])
Path(__file__).with_name('phase1b.json').write_text(json.dumps(out,indent=1))
print('wrote phase1b.json')
