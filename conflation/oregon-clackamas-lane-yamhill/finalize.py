import json,yaml,hashlib,os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).parent
phase=json.load(open(HERE/'phase1.json'))
# ref: county,status,eave,total,scores(massing,openings,features,materials,footprintFit),evidence,rejection,gaps,held
I={
'82003722':('clackamas','finished',4.3,14.45,(3.5,3.5,4,3.5,3),
 'Rural Gothic shiplap church main 26x40ft steep gable 4 triangular-arch windows/side, belfry+spire+cross N gable, 1965 narthex, 1929 S addition',
 ['Current 022572d4 named Macksburg Lutheran Church, place inside, point inside; polygon L: north lobe 12.8x24m delineated vs south E-W block 27.5x13.7m parsonage/other rejected as non-historic mass',
  'Church modelled at text dims 7.9x21.9m centred in north lobe only (lobe rule); cb5b0179 122m2 30.8m E rejected preschool/other'],
 ['South block not modelled; shared polygon split/redraw still needed for clean GERS','Belfry/spire heights photo proportions'],None),
'90000832':('clackamas','finished',3.6,7.0,(3.5,3,3.5,3.5,3),
 '1954 Wade Pipes square main volume courtyard, white stucco dark-board gables cedar hip, front porch, E 2st bay, daylight basement',
 ['Current 45e2adea contains exact 4101 South Shore Blvd, point inside; two angled lobes joined by neck: south lobe ~19x19m delineated square house, north lobe rejected garage/other merged mass',
  '9a10580e 4155 South Shore rejected neighbouring house'],
 ['North lobe not modelled; courtyard interior not modelled','Shared polygon split needed'],None),
'75001580':('clackamas','held',3.9,5.9,(3,3,2.5,3.5,1.5),
 '20x24ft frame church shiplap 3 windows N+S blind E W doors later vestibule E end',
 ['Current 1585c43b ML rectangle 8.4x11.8m/98.5m2 contains Rock Creek Church place, point 0.6m; but long axis N-S contradicts S long elevation+vestibule E, area vs ~60m2 church+vestibule',
  'Nearest others 62m+ farm buildings rejected'],
 ['HELD footprint-fit 1.5/5 orientation/oversize ML rectangle'],
 'Latest Overture 2026-12-16.0 ML footprint 1585c43b 8.4x11.8m/98.5m2 long axis N-S contradicts nomination 20x24ft church S long elevation + vestibule east (~60m2); identity plausible (Rock Creek Church place inside) but footprint-fit 1.5/5, held pending footprint redraw/rematch.'),
'93000456':('clackamas','held',6.6,9.0,(3,3,3,3,2),
 '2.5st Italianate 38x32ft + rear wing 30x24 + garage 30x24 weatherboard ornate porch/balcony polygonal bays paired chimneys',
 ['Current 64beee76 contains exact 14900 S Macksburg Rd point inside, but 401m2 hexagon no delineated lobe vs 247m2 house+wing+garage total',
  'c0188260 200m2 25.7m rejected unaddressed outbuilding/other'],
 ['HELD footprint-fit 2/5 merged oversize no lobe articulation'],
 'Latest Overture footprint 64beee76 401m2 vs house+wing+garage 247m2, hexagon merges extra mass with no delineated historic lobe; exact address identity but footprint-fit 2/5, held pending split/redraw.'),
'74001675':('clackamas','finished',5.2,8.2,(3.5,3.5,3.5,3.5,3.5),
 '1859 saltbox 2st E front 1st rear lean-to lapped siding large brick chimney box cornice small porch',
 ['REASSIGNED: rejected current 648ca816 201m2/25.7m long (contains 616 S Molalla but Dibble places 23.9m outside, VonderAhe library nearer)',
  'Accepted 23cf0b21 88.7m2 12.3x11.7m contains 620 S Molalla Ave + Molalla Area Historical Society/Dibble House Museum places inside, NRHP point 14.2m; saltbox scale fits'],
 ['Address 620 museum vs NRHP 616 adjacent numbering labelled assumptive','Old GERS packet superseded'],None),
'14000180':('clackamas','held',5.8,7.6,(3,3,3,3.5,2),
 'Georgian Revival Carnegie library 58x68ft brick pilasters pedimented portico window bands (embedded photos; Photos PDF not digitized)',
 ['Current 50ae14cc contains exact 606 John Adams St + Oregon City Public Library place, but 1270m2/49.6x47.5m merges original 367m2 with later expansion; original lobe not unambiguously delineated, NRHP point 89.5m W',
  'Ermatinger/Stevens-Crawford named houses rejected'],
 ['HELD footprint-fit 2/5 expansion merged, lobe identity unestablished'],
 'Latest Overture footprint 50ae14cc 1270m2 merges 58x68ft Carnegie library (367m2) with later expansion/adjacent mass; exact address/library place identity but historic lobe not delineated, footprint-fit 2/5, held pending split/rematch.'),
'93001502':('clackamas','held',5.0,6.2,(3,3,3,3,2),
 'Smith Motor 86.5x75ft Mission curvilinear parapet W half flat canopy gas bay E scored concrete',
 ['Current 9dbc7ffe contains 39150 Pioneer Blvd but 1390m2/63.5x27.6m vs 603m2 building; E/W lobes both plausible size, historic lobe identity unestablished',
  'Ace Hardware e90a6a34 rejected named other'],
 ['HELD footprint-fit 2/5 merged adjacent mass, lobe ambiguous'],
 'Latest Overture footprint 9dbc7ffe 1390m2/63.5m long vs 86.5x75ft building (603m2) merges adjacent mass; exact address inside but historic lobe ambiguous, footprint-fit 2/5, held pending split/rematch.'),
'91001558':('lane','finished',3.9,6.2,(3.5,3,3,3.5,2.5),
 '1.5st Bungalow house 30x46ft wood shingle pavilion hip/gable projecting porches raised foundation; barn/shed/garage separate',
 ['Current 24cc7692 contains exact 993 N Lane St, 183m2 vs 128m2 house+porches ~150m2, stepped polygon articulates house+porch mass',
  '7d0130d3 74.7m2 exact-address-near rejected too small/outbuilding; mini-storage rejected'],
 ['Oversize vs house plan labelled; complex barn/shed not modelled (main house only)'],None),
'98000206':('lane','finished',3.9,7.4,(3.5,3,4,3.5,3),
 'Queen Anne 1.5st hip octagonal SE turret conical cap wrap veranda S+E cant bays E dormer patterned frieze',
 ['Current 3071015b named Shinn Cottage contains exact 1308 Ash Ave point inside; L polygon south block 13x15.4m delineated cottage+turret+veranda, NW block rejected rear/garage mass',
  'Birch Ave Dental/South Lane Mental Health named rejected'],
 ['NW merged block not modelled; shared polygon split needed'],None),
'06000662':('lane','finished',3.9,7.0,(3.5,3.5,3.5,3.5,3),
 '1.5st Craftsman square-plan weatherboard side gable E dormer 6 casements E porch grouped posts 6/1 sash brick chimneys, detached garage',
 ['Current 3227ba9f contains exact 1718 Lincoln St; elongated 230m2 polygon west block ~13x13.2m delineated square house, east strip rejected garage/adjacent merged mass',
  'c75e0355 58.8m2 rejected garage-scale; c7384f2f 1744 Lincoln rejected neighbour'],
 ['East strip not modelled; shared polygon split needed'],None),
'83002159':('lane','finished',7.6,10.2,(3.5,3,3.5,3.5,2.5),
 '1914 2st shiplap hospital 38x56ft cross gables full-width 2st S veranda brackets',
 ['Current 40a0a9f3 named Pollard House Apartments contains exact 846 F St x3 + Springfield General Hospital place, point inside; 318m2 vs 198m2+veranda/rear addition, notch articulates rear mass',
  '51710782/6e1408e6 exact-address-near rejected adjacent apartment masses'],
 ['Oversize/rear addition merged labelled'],None),
'83002158':('lane','finished',7.2,11.8,(3.5,3,3,3,2.5),
 '2.5st Craftsman concrete block 30x75ft E-W hip bell-cast dormers faces W Oak wraparound porch',
 ['Current 44c94e07 contains exact 1143 Oak St x3; south block 25.4x11.8m delineated vs 22.9x9.1m house+porch, north strip rejected neighbouring/porch mass; NRHP point 16.7m S labelled',
  'Aurora Building/First Christian Church named rejected'],
 ['North strip not modelled; point offset labelled'],None),
'79002088':('lane','finished',4.6,8.4,(3,3,3.5,3.5,2.5),
 'Gothic Revival T-form shiplap main 16x20ft E gable lancet entry porch N wing 15x40ft 4/4 sash ornate brick chimneys',
 ['Current 51b021f9 contains exact 890 Aspen St, T-stepped polygon articulates main+wing vs 108m2 ground floor+porches, oversize labelled',
  'Nearest neighbours 17m+ rejected other houses'],
 ['Polygon oversize ~194m2 vs T plan+porches; fit borderline 2.5'],None),
'79002087':('lane','finished',5.2,7.6,(3.5,3.5,3.5,3.5,3.5),
 'Oregon Electric Station central 58x36ft 3 arches wings 41x30ft marquee balustrade hip roofs brick Georgian Revival',
 ['Current 60701f1f contains exact 27 E 5th Ave + Oregon Electric Station place; south strip 43.3x10.7m delineated station (text 140ft total) vs north adjacent complex rejected merged mass',
  'Eugene Depot/Amtrak named rejected other station'],
 ['North complex not modelled; shared polygon split needed'],None),
'72001083':('lane','held',9.0,13.5,(3.5,3.5,3.5,3,2),
 'Villard Hall 115x69ft brick/concrete corner pale mansard towers arched windows 1-3-1 salient cornice; Deady Hall separate',
 ['Current 9edd8339 named Villard Hall contains Villard/Robinson Theater places point inside, but 2740m2/78.8x44.8m merges Villard+University Theatre W; east block depth ~41m vs Villard 21m, no delineated 115x69ft lobe',
  'University Hall b576f140 rejected Deady/other hall; duplicate refs 72001083+72001082 combined listing retained'],
 ['HELD footprint-fit 2/5 duplicate/shared merged theatre'],
 'Latest Overture footprint 9edd8339 2740m2 merges Villard Hall (115x69ft) with University Theatre west, duplicate GERS for 72001083/72001082 combined listing; east block not delineated to Villard depth, footprint-fit 2/5, held pending split/rematch.'),
'87000344':('yamhill','held',3.4,5.8,(3,3,3,3.5,2),
 '1st Classic Revival clapboard 28x54ft medium gable rear shed wing small lattice porch',
 ['Current 0b42a8e1 contains exact 527 Church St but plain parallelogram 204m2 length ~24m vs 16.5m house, rear structures merged no articulation; NRHP point 45m E',
  'f7fff5a9 137m2 contains 531 Church rejected neighbour despite area fit'],
 ['HELD footprint-fit 2/5 length oversize merged rear'],
 'Latest Overture footprint 0b42a8e1 204m2 plain parallelogram ~24m long vs 28x54ft house (140m2) merges rear structures with no delineated lobe; exact address identity but footprint-fit 2/5, held pending split/redraw.'),
'83002180':('yamhill','finished',7.0,10.0,(3.5,3,3.5,3.5,2.5),
 '2.5st balloon frame 36x40ft low hip brackets chimneys dormers oriel/polygonal bay veranda',
 ['Current 3ef20b2f contains exact 434 NE Evans St + Yamhill County places, point 2.4m; 243m2 vs 134m2+veranda/bays stepped polygon articulates house mass',
  'Yamhill County Clerk 17e9e475 rejected named other'],
 ['Oversize vs ground plan labelled'],None),
'87000334':('yamhill','held',3.6,6.8,(3,3,3,3,2),
 'Bungalow shiplap gable brackets shed dormers grouped sash leaded window wrap porch rear garage house+garage 64x30ft',
 ['Current 79b05433 exact 521 Church St 0.8m point 6.4m, but 316m2 complex polygon vs 178m2 house+garage max, house lobe not unambiguously delineated',
  '874f5904 59.9m2 rejected too small/other'],
 ['HELD footprint-fit 2/5 merged porch/garage/adjacent'],
 'Latest Overture footprint 79b05433 316m2/23.7x25.1m vs house+garage 64x30ft (178m2 max) merges porch/garage/adjacent mass, historic lobe not delineated; footprint-fit 2/5, held pending split/rematch.'),
'87000335':('yamhill','held',7.6,8.4,(3,3.5,3.5,3.5,1.5),
 '2st brick Commercial Club-Stuckey 60x70ft cornice stringcourse 4-bay upper sash 3-bay storefronts arched entry',
 ['Current b8b16bb9 contains 306/308/310 Ferry St point inside but 1675m2/64x53m merged Dayton block shared neighbouring listings vs 390m2 building, no delineated 60x70ft lobe',
  'Neighbouring Alder St polygons rejected other block buildings'],
 ['HELD footprint-fit 1.5/5 shared merged block'],
 'Latest Overture footprint b8b16bb9 1675m2 merged Dayton block shared with neighbouring listings vs 60x70ft building (390m2); modelled at text dims for judge but footprint-fit 1.5/5, held pending block split/rematch.'),
'87000408':('yamhill','held',6.0,8.6,(3,3,3,3.5,1.5),
 'L-plan 2st shiplap gable boxed eaves 1/1 sash shed porch chamfered posts 25x34ft',
 ['Current 9c27efbc ML irregular 179m2 vs 79m2 L-plan house, exact 103 Ferry St 6m outside; merges additions/outbuildings no delineated lobe',
  '1df2abeb/eb61596f exact-address-near rejected neighbours larger'],
 ['HELD footprint-fit 1.5/5 ML oversize merged'],
 'Latest Overture ML footprint 9c27efbc 179m2 vs 25x34ft L-plan house (79m2) merges additions/outbuildings; footprint-fit 1.5/5, held pending split/redraw.'),
'100002598':('yamhill','finished',5.4,11.0,(3.5,3,3.5,3.5,3),
 'Barn c1895 54x52ft steep metal gable red drop siding fieldstone foundation sliding/hayloft doors (embedded photos)',
 ['Current e9de7ae2 point inside; main east block 17.4x17.1m delineated vs 16.5x15.8m barn, west strip rejected former outbuilding/breezeway merged mass',
  '540357db 503 S Park rejected neighbouring house'],
 ['West strip not modelled; shared polygon split needed'],None),
'87000333':('yamhill','held',3.4,5.6,(3,3,3,3.5,1.5),
 'T-plan 1st 26x32ft tongue-groove gable boxed eaves hip porch 4 turned posts 3 bays',
 ['Current afeaa9cc ML 207m2 contains exact 208 Alder St but vs 77m2 cottage merges adjacent mass, no delineated T-plan lobe; NRHP point 26.4m',
  '7ee7a9c8/12f4d3fb exact-address-near rejected neighbours similar oversize'],
 ['HELD footprint-fit 1.5/5 ML oversize merged'],
 'Latest Overture ML footprint afeaa9cc 207m2 vs 26x32ft T-plan house (77m2) merges adjacent mass; exact address identity but footprint-fit 1.5/5, held pending split/redraw.'),
}
county_name={'clackamas':'Clackamas','lane':'Lane','yamhill':'Yamhill'}
by={}
for ref,v in I.items(): by.setdefault(v[0],[]).append(ref)
for slug,refs in by.items():
 idx_path=ROOT/f'models/oregon/{slug}/index.yaml'; idx=yaml.safe_load(open(idx_path))
 for ref in refs:
  county,status,eave,total,scores,ev,rej,gaps,held=I[ref]
  rec=phase['records'][ref]
  # find existing entry by ref
  old_key=next(k for k,e in idx['models'].items() if ref in (e.get('nrhpRefs') or []))
  entry=idx['models'].pop(old_key)
  cand=next(c for c in rec['candidates'] if c['gers'].startswith({'74001675':'23cf0b21'}.get(ref,old_key[:8])))
  gers=cand['gers']; model_path=f"models/oregon/{slug}/models-by-gers/{gers}.gltf"
  data=(ROOT/model_path).read_bytes(); sha=hashlib.sha256(data).hexdigest()
  if old_key!=gers:
   old_file=ROOT/f"models/oregon/{slug}/models-by-gers/{old_key}.gltf"
   if old_file.exists(): old_file.unlink(); print('removed superseded',old_file)
  is_held=status=='held'
  entry.update({'gersId':gers,'status':status,'publishable':not is_held,'held':is_held,
   'heldReason':held,'heldRefs':entry.get('nrhpRefs') if is_held else [],'staleHeldReason':None,
   'modelFile':f'models-by-gers/{gers}.gltf','modelPath':model_path,'bytes':len(data),'sha256':sha})
  nr=(entry.get('metadata') or {}).get('nrhp') or {}
  entry['web']=[] if is_held else [{'ref':r,'name':rec['name'],'city':rec['city'],'county':county_name[slug],'address':rec['address'],
    'lon':cand['centroid'][0],'lat':cand['centroid'][1],'gers':gers,'manual':True,'assumptive':True,'eave':eave,'total':total,
    'bytes':len(data),'path':model_path,'iterations':2,'gaps':gaps,
    'materials':{'text':f'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{ref}.pdf','photos':f'https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{ref}.pdf','asset':f'https://npgallery.nps.gov/AssetDetail/NRIS/{ref}'},
    'matchEvidence':rej,'independentReview':False} for r in entry['nrhpRefs']]
  md=entry.setdefault('metadata',{})
  md['rematch20261228']={
   'overtureRelease':phase['release'],'envelope':'NRHP point +1km','crs':'WGS84; metric EPSG:32610',
   'phase1':'conflation/oregon-clackamas-lane-yamhill/phase1.json','candidateMap':f'conflation/oregon-clackamas-lane-yamhill/pages/{ref}-candidates.png',
   'chosenGers':gers,'previousGers':old_key,'distanceM':cand['distanceM'],'areaM2':cand['areaM2'],'widthM':cand['widthM'],'depthM':cand['depthM'],
   'name':cand['name'],'sources':cand['sources'],'nearAddresses':cand['nearAddresses'],'nearPlaces':cand['nearPlaces'],
   'rejectionReassignmentLobe':rej,
   'evidence':{'summary':ev,'materialsLinks':[f'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{ref}.pdf',f'https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{ref}.pdf',f'https://npgallery.nps.gov/AssetDetail/NRIS/{ref}'],
     'cache':[f'conflation/oregon-clackamas-lane-yamhill/cache/{ref}-Text.pdf',f'conflation/oregon-clackamas-lane-yamhill/cache/{ref}-Photos.pdf'],
     'readViewed':'Nomination text read (pdftotext Section 7/description) + photo sheets viewed 2026-12-28; 14000180/100002598 photos embedded in Text PDF (Photos PDF not digitized/stub) labelled'},
   'model':{'status':status,'file':model_path,'bytes':len(data),'sha256':sha,'iterations':2,'eaveHeightM':eave,'totalHeightM':total,
     'script':f'conflation/oregon-clackamas-lane-yamhill/{ref}.py','review':f'conflation/oregon-clackamas-lane-yamhill/{ref}-REVIEW.md',
     'renders':[f'conflation/oregon-clackamas-lane-yamhill/renders/{ref}-render1.png',f'conflation/oregon-clackamas-lane-yamhill/renders/{ref}-render2.png'],
     'reviewer':'same-agent critical judge second pass (depth 2/2, cannot spawn separate reviewer; NOT independent review)',
     'scores':dict(zip(['massingRoof','openingsBays','features','materials','footprintFit'],scores)),'gaps':gaps},
   'provenance':'Oregon held rematch 2026-12-28 first feasible lobe/merged/address/duplicate tranche: per-target +1km latest Overture via STAC (buildings/addresses/places), candidate rejection/reassignment/delineated-lobe, PDFs read/viewed, bespoke re-sculpt render1+judge fix+render2 same-agent labelled, footprint-fit >=2.5 publish else held; no manifest/push'}
  idx['models'][gers]=entry
  print(slug,ref,status,gers[:8],len(data),'fit',scores[-1])
  lines=[f"# {ref} {rec['name']} — REVIEW (Oregon held rematch 2026-12-28)","","County: "+county_name[slug]+f" | {rec['address']}, {rec['city']}",
   f"Match: GERS {gers} (previous {old_key}) distanceM {cand['distanceM']} areaM2 {cand['areaM2']} {cand['widthM']}x{cand['depthM']}m latest Overture {phase['release']} +1km envelope",
   "Rejection/reassignment/lobe: "+" ".join(rej),"",f"Evidence: {ev}",
   f"Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{ref}.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{ref}.pdf (cache conflation/oregon-clackamas-lane-yamhill/cache/{ref}-*.pdf, text read, photos viewed; embedded-photo label where applicable)","","## Iterations",
   "- render1 bespoke re-sculpt from text/photos rooted in latest footprint/delineated lobe",
   "- render2 same-agent critical judge fix (see script JUDGE r1 comment)","","## Critical judge (same-agent, depth 2/2 — NOT independent review)",
   f"Scores /5 massingRoof/openingsBays/features/materials/footprintFit: {scores} mean {round(sum(scores)/5,2)}. Footprint-fit >=2.5 required to publish.","","## Gaps"]+[f"- {g}" for g in gaps]+["",
   f"Result: {status}"+(f" {model_path} bytes={len(data)} sha256={sha}" if not is_held else f" — {held}")]
  (HERE/f'{ref}-REVIEW.md').write_text("\n".join(lines)+"\n")
 idx['overtureLatest']=phase['release']
 idx['pipelineChurnOregonCly20261228']={'date':'2026-12-28','refs':refs,'expansionM':1000,'phase1':'conflation/oregon-clackamas-lane-yamhill/phase1.json'}
 models=idx['models']
 idx['counts']={'entries':len(models),'finished':sum(e['status']=='finished' for e in models.values()),
  'held':sum(e['status']=='held' for e in models.values()),'queued':sum(e['status']=='queued' for e in models.values()),
  'publishableRefs':sum(len(e.get('web') or []) for e in models.values())}
 with open(idx_path,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
 print(slug,idx['counts'])
for f in (HERE/'renders').glob('*-v1.gltf'): f.unlink()
print('done')
