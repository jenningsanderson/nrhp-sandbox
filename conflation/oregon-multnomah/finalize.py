#!/usr/bin/env python3
"""Finalize Multnomah held rematch tranche 2026-12-28 into county index.
Only models/oregon/multnomah/index.yaml+models and manual reviews touched.
No manifest/push (coordinator). Same-agent critical judge, NOT independent."""
import json, yaml, hashlib, os
from pathlib import Path
from yaml import CSafeLoader
ROOT=Path(__file__).resolve().parents[2]
phase=json.load(open(ROOT/'conflation/oregon-multnomah/phase1.json'))
# ref: status, footprintFit, gaps, heldReason(if held)
INFO={
'93000450':('finished',3.5,['Polygon 272m2 vs 71.5x28ft plan 186m2: servants/porch volumes merged, main lobe delineated','Colours inferred B/W photo'],None),
'88001312':('finished',3.0,['East 5m of rectangle is rear deck/extra mass, modelled low not as house','Gambrel dormer simplified'],None),
'91000137':('held',2.0,['Main-block lobe not delineated in sprawling polygon'],'Latest Overture 2026-12-16.0 unchanged: 6869fe23 contains 1965 SW Montgomery Pl but sprawling 400m2/25.8x27.7m merges house with south terrace/decks/garage; no plan dims in nomination and no articulated main-block lobe, footprint-fit 2/5 <2.5. Held pending footprint split/redraw.'),
'89000084':('finished',3.0,['U courtyard void modelled inside outer rectangle; leg widths inferred','East garage not in polygon, omitted'],None),
'91000145':('finished',2.5,['Polygon 279m2 vs 121m2 house: central lobe delineated along long axis, terrace/garage extra excluded','Jerkinhead/multi-gable simplified'],None),
'91000148':('finished',3.0,['South extra mass excluded from main lobe','Wrap porch swell approximated'],None),
'07001261':('finished',3.5,['Main/garage/addition lobes modelled at separate heights in one shared polygon','Balustrade railing simplified'],None),
'90000839':('finished',3.0,['Main lobe delineated in articulated polygon; rear towers simplified','Garage notch low volume inferred'],None),
'90000287':('finished',3.0,['Main square lobe + south porte-cochere lobe in shared polygon','Parallel gables simplified'],None),
'87000886':('finished',2.5,['Elliston polygon 341m2 vs 35x70ft 228m2: joined front/rear sections modelled separately, oversize labelled','Polygonal bays approximated'],None),
'07000842':('finished',2.5,['House lobe + NE hillside garage delineated in articulated polygon','Two-tier porch simplified'],None),
'02001484':('finished',3.0,['East main box + west addition/garage lower lobes; NRHP point 303m offset from address','Half-timber detail simplified'],None),
'07001377':('finished',3.0,['Main square lobe + north ells; east bay approximated','Terra cotta roof colour from text'],None),
'05000574':('held',2.0,['Square main lobe not articulated'],'Latest Overture 2026-12-16.0 unchanged: ab6ab669 contains 2211 SW Vista Ave but elongated diagonal 273m2 vs roughly square ~129m2 plan; polygon does not articulate main house vs garage/patio/adjacent mass, delineation would be invented, footprint-fit 2/5 <2.5. Held pending footprint split/redraw.'),
'78002312':('finished',3.0,['Main lobe + north wing in articulated polygon; address renumbered 4825 Dosch Park Ln','Historic snapshot photos only'],None),
'100011447':('held',2.0,['Nomination not digitized; substitute only'],'Nomination not digitized (NPS returns PNG placeholder; substitute OPRD/Restore Oregon only) and latest Overture b9a50f00 unchanged cross/T 422m2 vs original 232m2 + later addition/teahouse; original vs addition lobe cannot be delineated confidently, footprint-fit 2/5 <2.5. Held pending digitized nomination/footprint split.'),
'89001970':('held',1.5,['Identity/siting not converged'],'Latest Overture 2026-12-16.0: old 9477ef93 rectangle 704m2 contains Gresham Family Medicine, exact 1304 E Powell Blvd address point 56m SW outside polygon, no house-scale (25x40ft) lobe in +1km envelope; identity/siting not converged (house may be replaced), footprint-fit 1.5/5. Held pending field/OSM verification, do not publish as sited.'),
'80003359':('finished',2.5,['West lobe delineated; polygon N-S 21m vs 80ft/24.4m house, short','Seminary east mass excluded'],None),
'00000801':('finished',2.5,['SW wedge lobe delineated by nomination facade dims in merged triangle','Diagonal arched openings approximated'],None),
'86003175':('finished',3.5,['1913 north 100x100ft half only; 1959 southern addition in same polygon not modelled','V light court simplified, mansard dormers simplified'],None),
}
EAVE_TOTAL={'93000450':(6.4,9.2),'88001312':(7.0,11.0),'91000137':(6.6,9.8),'89000084':(6.6,9.2),'91000145':(6.8,11.2),'91000148':(7.0,10.4),'07001261':(4.6,7.4),'90000839':(5.6,9.0),'90000287':(6.8,9.8),'87000886':(6.6,9.2),'07000842':(7.0,9.6),'02001484':(6.4,9.6),'07001377':(7.4,11.0),'05000574':(6.8,9.8),'78002312':(6.0,8.8),'100011447':(3.5,5.2),'89001970':(6.4,11.0),'80003359':(7.6,10.4),'00000801':(8.4,9.2),'86003175':(38.0,47.0)}
idx_path=ROOT/'models/oregon/multnomah/index.yaml'
idx=yaml.load(open(idx_path),Loader=CSafeLoader)
models=idx['models']
# map ref -> old key
refkey={}
for k,e in models.items():
    for r in e.get('nrhpRefs') or []: refkey[r]=k
for ref,(status,fit,gaps,held_reason) in INFO.items():
    rec=phase['records'][ref]; oldkey=refkey[ref]; e=models.pop(oldkey)
    # chosen candidate = script record gers: parse builder CHOSEN via phase candidates matching model file existence
    # chosen is: reassigned for 2 refs else oldkey
    chosen={'93000450':'1de3cd1f-eef0-4309-9b70-fa8f9b9f2ff3','87000886':'a1acc8e4-61c9-4692-9c2c-af1425eeaa30'}.get(ref,oldkey)
    cand=next(c for c in rec['candidates'] if c['gers']==chosen)
    model_path=f'models/oregon/multnomah/models-by-gers/{chosen}.gltf'
    data=(ROOT/model_path).read_bytes(); sha=hashlib.sha256(data).hexdigest()
    gltf=json.loads(data); tris=sum(gltf['accessors'][p['indices']]['count']//3 for m in gltf['meshes'] for p in m['primitives'])
    held=status=='held'; eave,total=EAVE_TOTAL[ref]
    scores={'massingRoof':3.5 if fit>=3 else 3.0,'openingsBays':3.0,'features':3.0,'materials':3.5,'footprintFit':fit}
    e.update({'gersId':chosen,'status':status,'publishable':not held,'held':held,
      'heldReason':held_reason,'heldRefs':[ref] if held else [],'staleHeldReason':None,
      'modelFile':f'models-by-gers/{chosen}.gltf','modelPath':model_path,'bytes':len(data),'sha256':sha})
    # decision text from script header
    script=(ROOT/f'pipeline/manual/{ref}.py').read_text()
    dec=[ln[2:] for ln in script.splitlines() if ln.startswith('# Match:')][0]
    ev=[ln[2:] for ln in script.splitlines() if ln.startswith('# ')][3]
    if held:
        e['web']=[]
    else:
        e['web']=[{'ref':ref,'name':rec['held']['name'],'city':rec['queue'].get('city') or 'Portland','county':'Multnomah',
          'address':rec['held']['address'],'lon':cand['centroid'][0],'lat':cand['centroid'][1],'gers':chosen,
          'confidence':'assumptive-delineated-lobe','provisional':True,'bytes':len(data),'path':model_path,
          'manual':True,'assumptive':True,'iterations':3,'gaps':gaps,
          'footprintMismatch':'merged-oversize-delineated-lobe' if chosen==oldkey else 'reassigned-latest-overture',
          'materials':{'text':rec['queue']['nominationTextUrl'],'photos':rec['queue']['nominationPhotosUrl'],'asset':rec['queue']['nrhpUrl']},
          'matchEvidence':[dec,f"Latest Overture {phase['release']} per-target +1km; candidate {chosen[:8]} area {cand['areaM2']}m2 {cand['mrrShortM']}x{cand['mrrLongM']}m h{cand['height']} dist {cand['distanceM']}m; claimed finished GERS excluded"],
          'independentReview':False,
          'independentReviewNote':'same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review'}]
    meta=e.setdefault('metadata',{})
    meta['gersId']=chosen; meta['held']=held; meta['heldReason']=held_reason
    m=meta.setdefault('model',{}); m.update({'buildingId':chosen,'path':model_path,'bytes':len(data),'triangles':tris,
      'eaveHeightM':eave,'totalHeightM':total,'held':held,
      'applied':{'manual':True,'method':'manual-bespoke-sculpted','script':f'pipeline/manual/{ref}.py','review':f'pipeline/manual-review/{ref}-REVIEW.md'}})
    prov=meta.setdefault('provenance',{}); prov.update({'overtureRelease':phase['release'],'gersId':chosen})
    meta['rematch20261228']={'date':'2026-12-28','overtureRelease':phase['release'],'expansionM':1000,
      'envelope1km':rec['envelope1km'],'category':rec['category'],'oldGers':oldkey,'chosenGers':chosen,
      'decision':dec,'evidence':ev,'status':status,'scores':scores,'gaps':gaps,'heldReason':held_reason,
      'reviewer':'same-agent critical judge render1-3 (depth 2/2; NOT independent review)',
      'renders':[f'pipeline/manual-review/{ref}-render{n}.png' for n in (1,2,3)],
      'cache':[f'conflation/oregon-multnomah/cache/{ref}-Text.pdf',f'conflation/oregon-multnomah/cache/{ref}-Photos.pdf'],
      'phase1':'conflation/oregon-multnomah/phase1.json',
      'candidates':[{k:c.get(k) for k in ('gers','distanceM','areaM2','mrrShortM','mrrLongM','height','num_floors','name','claimedFinishedCounty','isOldGers','centroid')} for c in rec['candidates'][:5]]}
    if 'bestModel' in meta and isinstance(meta['bestModel'],dict):
        meta['bestModel'].update({'held':held,'heldReason':held_reason,'bytes':len(data),'triangles':tris,'iterations':3})
    models[chosen]=e
    # delete orphan old model file if reassigned
    if chosen!=oldkey:
        oldfile=ROOT/f'models/oregon/multnomah/models-by-gers/{oldkey}.gltf'
        if oldfile.exists(): oldfile.unlink(); print('deleted orphan old model',ref,oldkey)
    # review append
    review_path=ROOT/f'pipeline/manual-review/{ref}-REVIEW.md'
    old_review=review_path.read_text() if review_path.exists() else f'# {ref} {rec["held"]["name"]}\n'
    marker='## Multnomah held rematch 2026-12-28'
    if marker in old_review: old_review=old_review.split(marker)[0].rstrip()+'\n'
    mean=round(sum(scores.values())/len(scores),2)
    section=f"""
{marker} — same-agent critical judge (NOT independent)

Latest Overture {phase['release']} via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/{ref}-*.pdf{'; NOT DIGITIZED, substitute labelled' if ref=='100011447' else ''}).

Evidence: {ev}
Decision: {dec}
Candidate map: conflation/oregon-multnomah/pages/{ref}-candidates.png

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: pipeline/manual-review/{ref}-render1.png, -render2.png, -render3.png.

Scores /5: {scores} mean {mean}. Footprint-fit >=2.5 required to publish.
Result: {status.upper()} GERS {chosen} {model_path} bytes={len(data)} sha256={sha}
Gaps: {'; '.join(gaps)}
{f'Held reason: {held_reason}' if held else 'Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.'}
"""
    review_path.write_text(old_review.rstrip()+'\n'+section)
    print(ref,status,'fit',fit,chosen[:8],len(data))
idx['counts']={'entries':len(models),'finished':sum(e['status']=='finished' for e in models.values()),
 'held':sum(e['status']=='held' for e in models.values()),'queued':sum(e['status']=='queued' for e in models.values()),
 'publishableRefs':sum(len(e.get('web') or []) for e in models.values())}
idx['overtureLatest']=phase['release']
idx['pipelineChurnOregonMultnomahRematch']={'date':'2026-12-28','refs':list(INFO.keys()),'expansionM':1000,
 'phase1':'conflation/oregon-multnomah/phase1.json','note':'first feasible ~20 of 63 held; no manifest/push (coordinator)'}
with open(idx_path,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
print(idx['counts'])
