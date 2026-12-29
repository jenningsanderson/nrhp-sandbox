import json,yaml,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
phase=json.load(open(ROOT/'conflation/rosebud-chouteau-churn/phase1.json'))
phase1b=json.load(open(ROOT/'conflation/rosebud-chouteau-churn/phase1b.json'))
chosen={'90000086':('rosebud','909c8459-6bd5-4fc0-946d-219fcaf029b4'),'90000087':('rosebud','0ffb28fa-debe-4d13-b94c-4a5a8202473a'),
'94001068':('rosebud','f0d646cb-9ecc-4372-9b73-6857ae054259'),'80002407':('chouteau','a1dcaef5-8ae3-480e-bd4e-98c1930a1e45'),
'76001121':('chouteau','bedbec01-530a-4be8-9898-bee07934b3cd'),'80002410':('chouteau','b1b182d8-0f33-4bc8-a6eb-53faacdc4cd7')}
info={
'90000086':dict(eave=3.1,total=6.15,scores={'massingRoof':4,'openingsBays':3.5,'features':3.5,'materials':4,'footprintFit':3},
 evidence=["Nearest cb708d59/b2dee74d (15-16m, S 6th Ave houses 250/242) rejected: NRHP point is a block west of listed 262 S 7th Ave; west-side-of-7th text + address sequence 209/241/245/262/280/350 S 7th places hall NW of 280 house",
 "5295fa09 (197.6m2, contains 280 South 7TH Avenue) rejected as hall: house-scale merged plan, not small single-level rectangular hall",
 "Reassigned 909c8459 (49.3m2, 8.6x5.6m rectangle, 87.6m from NRHP pt) immediately NW of 280 house along 7th Ave = 262 address position, small end-gable scale; marker at S7th/Front postal 278 corroborates vicinity. ASSUMPTIVE: could be ancillary building; no name/address point inside"],
 gaps=["Assumptive footprint (see evidence); if field/OSM shows hall merged into 5295fa09, rematch needed","Colours white stucco per text, B/W photo"],
 ev={'stories':1,'materials':'wood frame stucco over clapboard, stone foundation','roof':'end-gable corrugated metal','style':'vernacular gable-front c.1895','features':'entry E gable end transom, high narrow 2/2 windows symmetric, triangular pediments, red brick chimney rear W','quotes':['small single-level wood-framed building, rectangular in plan, with a wood-framed end-gable roof','only entry door is on the street (east) elevation','red brick chimney with a corbled cap is centered on the rear (west) wall']}),
'90000087':dict(eave=4.4,total=5.5,scores={'massingRoof':3.5,'openingsBays':3.5,'features':3.5,'materials':4,'footprintFit':4},
 evidence=["Nearest 0ffb28fa (13.3m, 108.1m2 OSM rectangle) accepted: N end of N 3rd Ave at Yellowstone River/dike, S facade vehicular entry orientation matches text",
 "7c158b77 (18.2m, 57.4m2 W) rejected: bridge-side smaller structure, not main rectangular brick station","f3468a87 (34.6m, contains 547 North 3RD Avenue) rejected: addressed house E"],
 gaps=["Windows largely blocked in 1989 photo; modeled as 2/2 per text remnants","Roof slight slope approximated"],
 ev={'stories':1,'materials':'load-bearing red brick, concrete foundation/floor','roof':'wood end-gable slight slope, asphalt','style':'vernacular industrial 1906','features':'reinforced corners, overhanging brick cornice, S vehicular overhead door metal lintel, concrete sills brick relieving arches','quotes':['single-level rectangular building constructed of load-bearing red brick with reinforced corners','primary (south) facade is marked by a large vehicular entry area']}),
'94001068':dict(eave=3.6,total=11.6,scores={'massingRoof':4,'openingsBays':4,'features':4.5,'materials':4,'footprintFit':4},
 evidence=["Nearest 258fd211 (22.7m, 120.2m2, contains 501 First Avenue) rejected: house NE, not L-plan school on Second Ave",
 "Reassigned f0d646cb (69.3m, 381.4m2 L-plan, 403 Second Avenue at S edge) : L-shaped plan, S entrance/bell-tower/window-bank composition matches photos; boundary excludes gymnasium W",
 "59a416ab (523m2 NW, 306 Third Street) rejected: 1965 steel gymnasium excluded by nomination boundary"],
 gaps=["Porch/tower positions inferred within L footprint from S photos","Interior not modeled"],
 ev={'stories':1,'materials':'wood weatherboard, concrete foundation','roof':'large hip flared eaves, wood shingle','style':'hip-roofed schoolhouse 1913/1915','features':'L-plan, S portico/porch, bell tower pyramidal roof flagpole open carillon crossbuck windows, banks double-hung windows, brick chimney','quotes':['large hip-roofed building that is L-shaped in plan','bell tower projecting upward from the center of the south-facing downslope of the roof']}),
'80002407':dict(eave=3.9,total=9.55,scores={'massingRoof':3.5,'openingsBays':3,'features':3.5,'materials':4,'footprintFit':2.5},
 evidence=["Nearest 903ad8af/2dc146af ML squares (14.8/32m) rejected: NRHP point at Fort Benton Bridge E of levee, not Front & 15th building",
 "Reassigned a1dcaef5 (152.5m2, named Fort Benton Chamber Of Commerce in latest Overture, 1421 Front St): Old Engine House houses Chamber Visitor Center (chamber brochure/search 2026-12-28), 22x60ft+rear addition ~133m2 vs 152.5 irregular footprint",
 "fc04a6b4 Wake Cup 1500 Front / b0ccd476 Benton Pharmacy (already Masonic 80002408 GERS) rejected: named other Front St buildings"],
 gaps=["Footprint irregular/widening NE, larger than 22x60ft+addition; footprint-fit judge 2.5/5 borderline pass, not held","Bell tower per nomination text absent in 1979 photos; modeled, flagged","Rear addition merged in footprint, not separately articulated"],
 ev={'stories':1.5,'materials':'local soft brick, board gable ends','roof':'jerkin-head gable metal','style':'1883 engine house','features':'22x60ft, two double doors, centre front gable extension, bell tower 5ft sq 11ft above ridge, two chimneys, rear flat addition','quotes':['one-and-one-half story rectangular building of local soft brick','22 feet wide and 60 feet long','bell tower extending eleven feet above the ridge and is five feet square']}),
'76001121':dict(eave=12.4,total=12.75,scores={'massingRoof':4,'openingsBays':3.5,'features':3.5,'materials':4,'footprintFit':4},
 evidence=["Nearest fdca14e1/c4be7901/a3b328cb (7-17m, River/Front 1100-block) rejected: NRHP point ~220m SW of hotel, buildings too small/not 3-story 115x85ft",
 "Reassigned bedbec01 (698.4m2, named Grand Union Hotel, OSM, 3 floors, h17.68 in Overture) containing Grand Union Hotel place (1 Grand Union Square) and Union Grille; 14th & Front vicinity, cream/red brick massing matches photo",
 "6433cd0f 921.8m2 contains 1103 Front rejected: Missouri River Lumber block SW"],
 gaps=["Overture height 17.68 rejected vs 3-story text/photo; eave 12.4 modeled","Window counts per facade approximate (photo 1 elevation)","Chimneys removed 1960s per text, not modeled; PDF photo3 is Chouteau Co Jail misfiled, ignored"],
 ev={'stories':3,'materials':'solid red brick, cream brick trim','roof':'low/flat behind parapet cornice','style':'Renaissance Revival eclectic 1882','features':'115x85ft, tall flattened-arch windows cream keystones, bold brick cornice, ground commercial windows','quotes':['building is three stories high and measures 115 feet long by 85 feet wide','distinct red brick is accented by the cream-colored brick used for the trim']}),
'80002410':dict(eave=3.0,total=7.3,scores={'massingRoof':4,'openingsBays':3.5,'features':4,'materials':4,'footprintFit':3.5},
 evidence=["Nearest 1a68b677 (18.2m, 61m2) rejected as main house: cabin-scale; main 26x40ft+porch ~115m2",
 "Reassigned b1b182d8 (34.2m, 111.8m2, contains 4890 Lonetree Stage Road point) S end of N cluster: main house with cabin/spring N of it per text layout",
 "88349361 (180.8m2 S) rejected: barn/feed-shed cluster S; aaca17e0 NW rejected: two-room cabin/spring cluster"],
 gaps=["6 other contributing resources (cabin, spring house, dugout, barn, feed sheds, corral) not modeled; main house only","Dormer/chimney positions approximate from text/photos"],
 ev={'stories':1.5,'materials':'hand-cut sandstone 1st story, board-and-batten/shingle gable ends','roof':'gambrel corrugated galvanized, shed dormers','style':'vernacular stone ranch/stage station c.1890-95','features':'26x40ft, S shed porch 6x26ft 4 turned posts, dormers E1/W3 windows, 2 chimneys, stone lintels/sills','quotes':['main structure is a story-and-one-half, 26 by 40','galvanized steel corrugated sheeted gambrel roof is interrupted by two small shed dormers','Across the front or south exposure is a shed porch 6x26 along the entire side']}),
}
for ref,(slug,gers) in chosen.items():
    idx_path=ROOT/f'models/montana/{slug}/index.yaml'; idx=yaml.safe_load(open(idx_path))
    rec=phase['records'][ref]; q=rec['queue']; cand=next(c for c in phase1b[ref]['buildings'] if c['gers']==gers)
    top5=[{k:c.get(k) for k in ('gers','distM','area','w','d','h','floors','name','src','centroid','geometry')} for c in sorted(phase1b[ref]['buildings'],key=lambda x:x['distM'])[:5]]
    if gers not in top5[0].values() and all(t['gers']!=gers for t in top5): top5.append({k:cand.get(k) for k in ('gers','distM','area','w','d','h','floors','name','src','centroid','geometry')})
    p=ROOT/f'models/montana/{slug}/models-by-gers/{gers}.gltf'; data=p.read_bytes(); sha=hashlib.sha256(data).hexdigest()
    inf=info[ref]
    entry={'gersId':gers,'nrhpRefs':[ref],'status':'finished','publishable':True,'held':False,'heldReason':None,'heldRefs':[],'staleHeldReason':None,
     'county':q['county'],'countySlug':slug,'alsoInCounties':[],'modelFile':f'models-by-gers/{gers}.gltf',
     'modelPath':f'models/montana/{slug}/models-by-gers/{gers}.gltf','bytes':len(data),'sha256':sha,
     'web':[{'ref':ref,'name':q['name'],'city':q['city'],'county':q['county'],'address':q['address'],'lon':cand['centroid'][0],'lat':cand['centroid'][1],
             'gers':gers,'manual':True,'assumptive':True,'eave':inf['eave'],'total':inf['total'],'bytes':len(data),
             'path':f'models/montana/{slug}/models-by-gers/{gers}.gltf','iterations':3,'gaps':inf['gaps'],
             'materials':{'text':q['nominationTextUrl'],'photos':q['nominationPhotosUrl'],'asset':q['nrhpUrl']}}],
     'metadata':{
       'nrhp':{'ref':ref,'name':q['name'],'category':'building','address':q['address'],'city':q['city'],'county':q['county'],'state':'Montana','lon':q['lon'],'lat':q['lat'],'listed':q.get('certDate'),'description':q.get('description'),'contributingBuildings':q.get('contributingBuildings'),'nominationTextUrl':q['nominationTextUrl'],'nominationPhotosUrl':q['nominationPhotosUrl'],'nrhpUrl':q['nrhpUrl']},
       'match':{'status':'matched','gers':gers,'tier':q.get('tier'),'queueScore':q.get('score'),'distanceM':cand['distM'],'areaM2':cand['area'],'assumptive':True,'evidence':inf['evidence'],'candidates':top5,'overtureRelease':phase['release'],'bounds':rec['envelope1km'],'expansionM':1000},
       'evidence':{**inf['ev'],'materialsLinks':[q['nominationTextUrl'],q['nominationPhotosUrl'],q['nrhpUrl']],'cache':[f'conflation/rosebud-chouteau-churn/cache/{ref}-Text.pdf',f'conflation/rosebud-chouteau-churn/cache/{ref}-Photos.pdf'],'label':None,'readViewed':'Section 7 text read (pdftotext) + photo pages viewed (pdftoppm contact sheet) 2026-12-28'},
       'model':{'status':'finished','file':f'models/montana/{slug}/models-by-gers/{gers}.gltf','bytes':len(data),'sha256':sha,'iterations':3,'eaveHeightM':inf['eave'],'totalHeightM':inf['total'],'script':f'pipeline/manual/{ref}.py','review':f'pipeline/manual-review/{ref}-REVIEW.md','reviewer':'same-agent critical judge second pass (depth 2/2, cannot spawn separate reviewer; NOT independent review)','scores':inf['scores'],'gaps':inf['gaps']},
       'provenance':{'method':'MANUAL bespoke from nomination Section 7 read + photo pages viewed, rooted in latest Overture 2026-12-16.0 footprint (STAC-discovered, range-read per-target 1km envelope), candidate rejection/reassignment, render-vs-photo iteration x3 incl same-agent critical judge; no generic generator, no photo textures','phase1':'conflation/rosebud-chouteau-churn/phase1.json','phase1b':'conflation/rosebud-chouteau-churn/phase1b.json','iterations':['render1 initial sculpt vs photos','render2 judge fixes (see REVIEW.md)','render3 same-agent critical judge pass'],'renders':[f'pipeline/manual-review/{ref}-render{i}.png' for i in (1,2,3)]}}}
    idx['models'][gers]=entry
    idx['overtureLatest']=phase['release']
    idx['pipelineChurnRosebudChouteau']={'date':'2026-12-28','scope':f"{q['county']} unmatched Tier B not in index (3)",'expansionM':1000,'crs':'WGS84; metric EPSG:32612','phase1':'conflation/rosebud-chouteau-churn/phase1.json'}
    models=idx['models']
    idx['counts']={'entries':len(models),'finished':sum(e['status']=='finished' for e in models.values()),'held':sum(e['status']=='held' for e in models.values()),'queued':sum(e['status']=='queued' for e in models.values()),'publishableRefs':sum(len(e.get('web') or []) or (len(e['nrhpRefs']) if e['publishable'] else 0) for e in models.values())}
    with open(idx_path,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
    scores=inf['scores']; mean=round(sum(scores.values())/len(scores),2)
    lines=[f"# {ref} {q['name']} — REVIEW (Rosebud/Chouteau churn 2026-12-28)","",
     f"Match: matched GERS {gers} assumptive=True tier {q.get('tier')} distanceM {cand['distM']} areaM2 {cand['area']}",
     "Evidence: "+"; ".join(inf['evidence']),"",
     f"Nomination: {q['nominationTextUrl']} | {q['nominationPhotosUrl']} (cache conflation/rosebud-chouteau-churn/cache/{ref}-*.pdf, Section 7 read, photos viewed)","",
     "## Iterations","- render1 initial bespoke sculpt rooted in latest-Overture footprint, compared vs nomination photos",
     "- render2 judge fixes: Ingomar steeper hips/taller tower; Engine smaller bell tower/door+dormer reposition; Grand Union denser windows; Lonetree SE gable windows; BLE/Pumping unchanged (passed)",
     "- render3 same-agent critical judge re-render, no further change","",
     "## Critical judge (same-agent second pass, depth limit — NOT independent review)",
     f"Scores /5: {scores} mean {mean}. Footprint-fit >=2.5 required to publish.","",
     "## Gaps"]+[f"- {g}" for g in inf['gaps']]+["",
     f"Result: finished models/montana/{slug}/models-by-gers/{gers}.gltf bytes={len(data)} sha256={sha}"]
    (ROOT/f'pipeline/manual-review/{ref}-REVIEW.md').write_text("\n".join(lines)+"\n")
    print(ref,slug,idx['counts'],len(data))
