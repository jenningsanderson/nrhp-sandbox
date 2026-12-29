import json, yaml, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
idx_path=ROOT/'models/montana/big_horn/index.yaml'
idx=yaml.safe_load(open(idx_path))
info={
'91000371':{'eave':3.3,'total':6.45,'scores':{'massingRoof':3.5,'openingsBays':3.5,'features':4,'materials':3.5,'footprintFit':4},
 'iter':['render1 az35 SE view, roof too steep, S dormer windows slits buried in slope, porch screen solid','render2 az305 SW photo view, ridge lowered, dormers proud/taller, screen mullions added (invisible: <0.2m boxes skipped by walls())','render3 JUDGE same-agent: mullions widened >=0.2m, dormer centre divider for two pairs'],
 'gaps':['Garage E rear contributing separate footprint not modeled','Shingle/clapboard bands simplified, colours from B/W photo + text only','NE footprint notch is ML geometry, roof prism covers it']},
'91000374':{'eave':3.55,'total':6.85,'scores':{'massingRoof':3.5,'openingsBays':3,'features':4,'materials':3.5,'footprintFit':3},
 'iter':['render1 NE view, sunroom full-length dark band, chimneys too tall','render2 sunroom shortened+mullions (zebra), chimneys lowered, ridge lowered','render3 JUDGE same-agent: sunroom mullions thinned/spaced, glass lightened, brick colour restored after comment ate assignment'],
 'gaps':['ML footprint N front narrower than photo triple-window facade; front windows compressed','Intersecting roof simplified to two prisms','Colours inferred from B/W photos']},
'91000372':{'eave':3.45,'total':6.6,'scores':{'massingRoof':3.5,'openingsBays':3.5,'features':3.5,'materials':3.5,'footprintFit':4},
 'iter':['render1 S dormer buried slits, porch screen hidden, E gable upper windows inside wall','render2 dormer proud/taller, porch proud, gable windows proud, ridge lowered','render3 JUDGE same-agent: N dormer lowered (tower above ridge), porch mullions widened'],
 'gaps':['Stucco garage E rear contributing separate footprint not modeled','Screen porch mullion rhythm simplified']},
'91000380':{'eave':3.45,'total':6.85,'scores':{'massingRoof':3.5,'openingsBays':3,'features':4,'materials':3.5,'footprintFit':3.5},
 'iter':['render1 NW view, chimneys too tall, W gable upper windows buried, NE chimney on dormer','render2 chimneys lowered/moved, gable windows proud, porch mullions','render3 JUDGE same-agent: mullions widened, roof overhang spike reduced'],
 'gaps':['Porch gable merges into main roof slope','Trellises/landscaping not modeled','Rear gambrel basement entry simplified']},
'87001276':{'scores':{'massingRoof':0,'openingsBays':0,'features':0,'materials':0,'footprintFit':1},
 'iter':['No sculpt: footprint absent in latest Overture, nearest are Helen St houses; forcing a house footprint would fabricate siting'],
 'gaps':['Held unmatched; needs field/OSM footprint or rematch if jail extant']}}
for key,e in idx['models'].items():
    ref=e['nrhpRefs'][0]
    if ref not in info: continue
    meta=e['metadata']; nrhp=meta['nrhp']
    if ref=='87001276':
        e['status']='held'; e['publishable']=False; e['held']=True; e['web']=[]
        meta['model']={'status':'held','file':None,'iterations':0,'reviewer':'same-agent critical judge (depth limit, not independent)','scores':info[ref]['scores']}
        meta['provenance']['review']='pipeline/manual-review/87001276-REVIEW.md'
    else:
        p=ROOT/e['modelPath'] if e.get('modelPath') else ROOT/f"models/montana/big_horn/models-by-gers/{key}.gltf"
        data=p.read_bytes(); sha=hashlib.sha256(data).hexdigest()
        e.update({'status':'finished','publishable':True,'held':False,'heldReason':None,'heldRefs':[],
                  'modelFile':f'models-by-gers/{key}.gltf','modelPath':f'models/montana/big_horn/models-by-gers/{key}.gltf',
                  'bytes':len(data),'sha256':sha})
        e['web']=[{'ref':ref,'name':nrhp['name'],'city':nrhp['city'],'county':'Big Horn','address':nrhp['address'],
                   'lon':nrhp['lon'],'lat':nrhp['lat'],'gers':key,'manual':True,'assumptive':True,
                   'eave':info[ref]['eave'],'total':info[ref]['total'],'bytes':len(data),
                   'path':e['modelPath'],'iterations':3,'gaps':info[ref]['gaps'],
                   'materials':{'text':nrhp['nominationTextUrl'],'photos':nrhp['nominationPhotosUrl'],'asset':nrhp['nrhpUrl']}}]
        meta['model']={'status':'finished','file':e['modelPath'],'bytes':len(data),'sha256':sha,'iterations':3,
                       'eaveHeightM':info[ref]['eave'],'totalHeightM':info[ref]['total'],
                       'script':f'pipeline/manual/{ref}.py','review':f'pipeline/manual-review/{ref}-REVIEW.md',
                       'reviewer':'same-agent critical judge second pass (depth 2/2, cannot spawn separate reviewer; NOT independent review)',
                       'scores':info[ref]['scores'],'gaps':info[ref]['gaps']}
        meta['provenance'].update({'method':'MANUAL bespoke from nomination Section 7 read + photo pages viewed, rooted in latest Overture 2026-12-16.0 footprint, render-vs-photo iteration x3 incl same-agent critical judge pass; no generic generator, no photo textures',
                                   'iterations':info[ref]['iter'],'renders':[f'pipeline/manual-review/{ref}-render{i}.png' for i in (1,2,3)]})
    # REVIEW.md
    scores=info[ref]['scores']; mean=round(sum(scores.values())/len(scores),2)
    lines=[f"# {ref} {nrhp['name']} — REVIEW (Big Horn churn 2026-12-28)","",
      f"Match: {meta['match']['status']} GERS {meta['match']['gers']} assumptive={meta['match']['assumptive']} tier {meta['match']['tier']} distanceM {meta['match']['distanceM']}",
      "Evidence: "+"; ".join(meta['match']['evidence']),"",
      f"Nomination: {nrhp['nominationTextUrl']} | {nrhp['nominationPhotosUrl']} (cache conflation/big-horn-churn/cache/{ref}-*.pdf, Section 7 read, photos viewed)","",
      "## Iterations"]+[f"- {x}" for x in info[ref]['iter']]+["",
      "## Critical judge (same-agent second pass, depth limit — NOT independent review)",
      f"Scores /5: {scores} mean {mean}. Footprint-fit >=2.5 required to publish; jail held at 1.",
      "","## Gaps"]+[f"- {x}" for x in info[ref]['gaps']]+["",
      f"Result: {e['status']}"+(f" {e['modelPath']} bytes={e['bytes']} sha256={e['sha256']}" if e['status']=='finished' else f" — {e['heldReason']}")]
    (ROOT/f'pipeline/manual-review/{ref}-REVIEW.md').write_text("\n".join(lines)+"\n")
    print(ref,e['status'],e.get('bytes'))
models=idx['models']
idx['counts']={'entries':len(models),'finished':sum(e['status']=='finished' for e in models.values()),
 'held':sum(e['status']=='held' for e in models.values()),'queued':sum(e['status']=='queued' for e in models.values()),
 'publishableRefs':sum(len(e.get('web') or []) or (len(e['nrhpRefs']) if e['publishable'] else 0) for e in models.values())}
with open(idx_path,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
print(idx['counts'])
