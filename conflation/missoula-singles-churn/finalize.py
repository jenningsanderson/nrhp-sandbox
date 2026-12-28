import yaml,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
# ref: county slug, eave, total, scores(massing,openings,features,materials,footprint), gaps
F={
'11000701':('missoula',3.4,9.0,(4,4,4,4,3),['ML footprint 20.7x4.7m narrower than nominal 52x24ft church; labelled','Photos PDF not digitized; Text PDF exterior photos pp23-24 used as substitute','Stained-glass lancets simplified, no photo textures']),
'86000584':('missoula',3.1,6.9,(3,2.5,3,3.5,3),['Main lodge only; other 19 contributing log structures not modeled','Irregular ML polygon under-traces nominal 76x60ft lodge; roof prism simplified','Entry porch slab/posts removed by judge (floating); door panels remain']),
'00001522':('deer_lodge',7.2,8.35,(4,3.5,3.5,3.5,4),['Footprint contains 115 W Commercial vs listed 125; also known 109 Hickory','South 2-story addition zone inferred within single rectangle','Diamond parapet panels approximated as blocks']),
'87002306':('silver_bow',4.6,10.9,(3.5,3.5,4,3.5,3),['Rectangle merges 1917 school + 1955 rear extension; gable projections not traced','Rear extension modelled as flat-roof north strip','Terra-cotta detail simplified to bands/towers']),
'97000974':('liberty',4.35,9.85,(4,4,4,3,4),['Siding colour from B/W photo (dark) + museum use; lettering not modelled','Bell tower louvres simplified']),
'79001415':('park',3.55,6.9,(3.5,3,3.5,3.5,3.5),['Front orientation inferred from photo looking east','Screened porch/bay simplified; flat-deck balustrade rails only','Ashlar coursing as bands, no stone texture']),
'91000422':('stillwater',3.35,6.9,(3.5,3.5,3.5,4,4),['Rear wing/enclosed NW porch inferred within rectangle','Scalloped gable shingles not textured','Dormers simplified gable forms']),
'86002787':('granite',3.45,6.55,(3.5,3,3,3.5,3.5),['Single exterior photo (looking NE); other elevations inferred','Garage east via breezeway not separate footprint, not modeled','Intersecting roofs simplified prisms']),
'82003173':('lake',2.45,4.55,(4,4,3.5,4,3),['ML footprint 8.6x6.0m oversize vs nominal 24x16ft; labelled','Gravesite parcel not modeled','Log channelling as course bands']),
'94000140':('meagher',7.0,9.48,(4,4,4,3.5,3.5),['Pediment lettering WELLMAN BLOCK 1911 not fabricated as texture; geometry only','Amethyst transom glass desaturated by judge','Rear stair simplified']),
'11000951':('jefferson',7.3,8.4,(3.5,3.5,3,3.5,3),['Stepped ML polygon merges additions N/W; zones inferred','Canted SE entry added as feature; ML corner not canted','Photos PDF not digitized; Text PDF photo pages used']),
}
H={'94000865':('hill',(0,0,0,0,1),['Held: exact-address footprint is merged 1682.6m2 block containing neighbours; 1939 L-shaped station is only part. Footprint-fit <2.5/5, needs footprint splitting. No model.']),
'97000501':('custer',(0,0,0,0,1),['Held unmatched: 22.5m2 jail missing from Overture/ML; no candidate <39.8m2 within 250m. Forcing nearest would fabricate. No model.'])}
ITER=['render1 bespoke sculpt from Section 7 + photos, rooted in Overture 2026-12-16.0 footprint',
'render2 largest render-vs-photo discrepancy fixed (roof/orientation/porch/viewpoint per script comments)',
'render3 same-agent critical judge pass fix applied; scores below']
counties={}
for ref,(slug,eave,total,sc,gaps) in F.items(): counties.setdefault(slug,{})[ref]=(eave,total,sc,gaps,False)
for ref,(slug,sc,gaps) in H.items(): counties.setdefault(slug,{})[ref]=(None,None,sc,gaps,True)
for slug,refs in counties.items():
 p=ROOT/f'models/montana/{slug}/index.yaml'; idx=yaml.safe_load(open(p))
 for key,e in idx['models'].items():
  ref=e['nrhpRefs'][0]
  if ref not in refs: continue
  eave,total,sc,gaps,held=refs[ref]
  scores={'massingRoof':sc[0],'openingsBays':sc[1],'features':sc[2],'materials':sc[3],'footprintFit':sc[4]}
  meta=e['metadata']; nrhp=meta['nrhp']
  if held:
   e['status']='held'; e['publishable']=False; e['held']=True; e['web']=[]
   if not e.get('heldReason'): e['heldReason']=gaps[0]
   meta['model']={'status':'held','file':None,'iterations':0,'reviewer':'same-agent critical judge (depth 2/2, NOT independent)','scores':scores,'gaps':gaps}
   meta.setdefault('provenance',{})['review']=f'pipeline/manual-review/{ref}-REVIEW.md'
  else:
   mp=ROOT/f'models/montana/{slug}/models-by-gers/{key}.gltf'; data=mp.read_bytes(); sha=hashlib.sha256(data).hexdigest()
   e.update({'status':'finished','publishable':True,'held':False,'heldReason':None,'heldRefs':[],
     'modelFile':f'models-by-gers/{key}.gltf','modelPath':f'models/montana/{slug}/models-by-gers/{key}.gltf',
     'bytes':len(data),'sha256':sha})
   e['web']=[{'ref':ref,'name':nrhp['name'],'city':nrhp['city'],'county':nrhp['county'],'address':nrhp['address'],
     'lon':nrhp['lon'],'lat':nrhp['lat'],'gers':key,'manual':True,'assumptive':bool(meta['match'].get('assumptive')),
     'eave':eave,'total':total,'bytes':len(data),'path':e['modelPath'],'iterations':3,'gaps':gaps,
     'materials':{'text':nrhp['nominationTextUrl'],'photos':nrhp['nominationPhotosUrl'],'asset':nrhp['nrhpUrl']}}]
   meta['model']={'status':'finished','file':e['modelPath'],'bytes':len(data),'sha256':sha,'iterations':3,
     'eaveHeightM':eave,'totalHeightM':total,'script':f'pipeline/manual/{ref}.py',
     'review':f'pipeline/manual-review/{ref}-REVIEW.md',
     'reviewer':'same-agent critical judge second pass (depth 2/2, cannot spawn separate reviewer; NOT independent review)',
     'scores':scores,'gaps':gaps}
   meta.setdefault('provenance',{}).update({'method':'MANUAL bespoke from nomination Section 7 read + photo pages viewed, rooted in latest Overture 2026-12-16.0 footprint (per-target 1km envelope), render-vs-photo iteration x3 incl same-agent critical judge; no generic generator, no photo textures',
     'iterations':ITER,'renders':[f'pipeline/manual-review/{ref}-render{i}.png' for i in (1,2,3)]})
  mean=round(sum(scores.values())/5,2)
  lines=[f"# {ref} {nrhp['name']} — REVIEW (Missoula+singles churn B 2026-12-28)","",
   f"County: {nrhp['county']} ({slug})  Match: {meta['match']['status']} GERS {meta['match'].get('gers')} assumptive={meta['match'].get('assumptive')} tier {meta['match'].get('tier')} distanceM {meta['match'].get('distanceM')}",
   "Evidence: "+"; ".join(meta['match'].get('evidence') or []),"",
   f"Nomination: {nrhp['nominationTextUrl']} | {nrhp['nominationPhotosUrl']} (cache conflation/missoula-singles-churn/cache/{ref}-*.pdf, Section 7 read, photos viewed)","",
   "## Iterations"]+[f"- {x}" for x in (ITER if not held else ['No sculpt: held demote, see gaps'])]+["",
   "## Critical judge (same-agent second pass, depth 2/2 — NOT independent review)",
   f"Scores /5: {scores} mean {mean}. Footprint-fit <2.5 => held demote.","",
   "## Gaps"]+[f"- {x}" for x in gaps]+["",
   f"Result: {e['status']}"+(f" {e['modelPath']} bytes={e['bytes']} sha256={e['sha256']}" if e['status']=='finished' else f" — {e.get('heldReason')}")]
  (ROOT/f'pipeline/manual-review/{ref}-REVIEW.md').write_text("\n".join(lines)+"\n")
  print(slug,ref,e['status'],e.get('bytes'),e.get('sha256'))
 models=idx['models']
 idx['counts']={'entries':len(models),'finished':sum(x['status']=='finished' for x in models.values()),
  'held':sum(x['status']=='held' for x in models.values()),'queued':sum(x['status']=='queued' for x in models.values()),
  'publishableRefs':sum(len(x.get('web') or []) or (len(x['nrhpRefs']) if x['publishable'] else 0) for x in models.values())}
 with open(p,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
 print(slug,idx['counts'])
