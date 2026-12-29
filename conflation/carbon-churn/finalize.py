import json, yaml, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
idx_path=ROOT/'models/montana/carbon/index.yaml'
idx=yaml.safe_load(open(idx_path))
info={
'92001780':{'eave':3.05,'total':7.05,'scores':{'massingRoof':4,'openingsBays':3.5,'features':4,'materials':3.5,'footprintFit':3.5},
 'iter':['render1 NE view, gambrel-end fan bottom hole (white triangle), N chimney through dormer oversized, porch/rear roof slabs',
 'render2 fan closed, low-hip porch + N rear hip, chimneys moved to N-wall W end + W wall',
 'render3 JUDGE same-agent: N chimney slimmed/lowered; gambrel+dormers+enclosed porch match E/S photos'],
 'gaps':['Barn/garage W end lot (c2e946f3) contributing, separate footprint not modeled','Footprint merges porch+main+rear additions; zone splits inferred from text/photo','Address point inside is 12 Montana Ave N vs listed 10 N Montana (assumptive flagged)','Colours from B/W photos + text materials']},
'89000155':{'eave':2.70,'total':4.55,'scores':{'massingRoof':3.5,'openingsBays':3,'features':3.5,'materials':4,'footprintFit':3.5},
 'iter':['render1 axis-aligned roofs overwhelmed irregular plan, S openings floating, chimney hidden',
 'render2 roofs lowered, chimney SW, openings moved to assumed S wall - still floating (plan rotated)',
 'render3 JUDGE same-agent: roof/openings/chimney rotated ~19deg to diagonal S wall in footprint; long log elevation + E ell + W stone stack match photos'],
 'gaps':['13 other contributing resources (cabins, bunk/store, shop, garage, corrals etc) not modeled; main house only','ML footprint irregular/merged ells; roof prisms simplified vs actual intersecting ell roofs','North fenestration inferred; interior 12-room plan not modeled','Colours from B/W photos + log/shingle text']},
'87001246':{'scores':{'massingRoof':0,'openingsBays':0,'features':0,'materials':0,'footprintFit':1},
 'iter':['No sculpt: demolished per Carbon County Preservation Plan updated 2022; nearest footprint is Bridger Town Hall/Police, forcing it would fabricate siting/form'],
 'gaps':['Held unmatched census entry; no model file','If a surviving elevator-complex section is later verified in field/OSM, rematch cf0ce096 merged polygon would need footprint splitting']}}
for key,e in idx['models'].items():
    ref=e['nrhpRefs'][0]
    if ref not in info: continue
    meta=e['metadata']; nrhp=meta['nrhp']
    if ref=='87001246':
        e['status']='held'; e['publishable']=False; e['held']=True; e['web']=[]
        meta['model']={'status':'held','file':None,'iterations':0,'reviewer':'same-agent critical judge (depth limit, not independent)','scores':info[ref]['scores']}
        meta['provenance']['review']='pipeline/manual-review/87001246-REVIEW.md'
    else:
        p=ROOT/f"models/montana/carbon/models-by-gers/{key}.gltf"
        data=p.read_bytes(); sha=hashlib.sha256(data).hexdigest()
        e.update({'status':'finished','publishable':True,'held':False,'heldReason':None,'heldRefs':[],
                  'modelFile':f'models-by-gers/{key}.gltf','modelPath':f'models/montana/carbon/models-by-gers/{key}.gltf',
                  'bytes':len(data),'sha256':sha})
        e['web']=[{'ref':ref,'name':nrhp['name'],'city':nrhp['city'],'county':'Carbon','address':nrhp['address'],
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
    scores=info[ref]['scores']; mean=round(sum(scores.values())/len(scores),2)
    lines=[f"# {ref} {nrhp['name']} — REVIEW (Carbon churn 2026-12-28)","",
      f"Match: {meta['match']['status']} GERS {meta['match']['gers']} assumptive={meta['match']['assumptive']} tier {meta['match']['tier']} distanceM {meta['match']['distanceM']}",
      "Evidence: "+"; ".join(meta['match']['evidence']),"",
      f"Nomination: {nrhp['nominationTextUrl']} | {nrhp['nominationPhotosUrl']} (cache conflation/carbon-churn/cache/{ref}-*.pdf, Section 7 read, photos viewed)","",
      "## Iterations"]+[f"- {x}" for x in info[ref]['iter']]+["",
      "## Critical judge (same-agent second pass, depth limit — NOT independent review)",
      f"Scores /5: {scores} mean {mean}. Footprint-fit >=2.5 required to publish; Wool held at 1.",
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
