import json, yaml, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
phase=json.load(open(ROOT/'conflation/tierc-t3/phase1.json'))
phaseb=json.load(open(ROOT/'conflation/tierc-t3/phase1b.json'))
# ref: countySlug, chosen GERS or None, status, eave,total,scores,evidence,rejection,gaps,heldReason
INFO={
'80002425':dict(slug='missoula',gers='c4943112-6d19-4b68-818e-1fd9e6558505',status='finished',eave=4.3,total=10.3,
 scores=dict(massingRoof=3,openingsBays=3,features=3.5,materials=4,footprintFit=3),
 ev=dict(stories='1.5 barn (complex of 13)',materials='white frame drop siding, green asphalt shingles, Cape Cod shutters/dormers',roof='gambrel, 2 cupolas/weathervanes',style='CCC Cape Cod 1934',features='Feature 3 barn 39x90ft, sliding doors each end, stall windows, scales in front; other 12 complex buildings not modeled',quotes=['thirteen white frame buildings constructed by the Civilian Conservation Corps in 1934','The 39x90 barn has a gambrel type roof, allowing for hay storage, with two ventilation cupolas']),
 rej=["c4943112 (79m,462m2,39.1x11.7m) accepted assumptive as Feature 3 barn: width 11.7m=39ft barn width, long rectangle SW of complex at entrance; length 39m vs 90ft/27.4m barn = ML merge with sheltered scales/lean-to in front (feature 2), footprint-fit 3/5 labelled",
      "6cd9e2b5 nearest (65m,204m2, contains 20240 Ninemile Road) and 784f99fb named Ninemile Ranger Station (131m,212m2,20270 Ninemile) rejected for barn entry: house/office-scale addressed buildings NE/N, not gambrel barn",
      "23ee3a3f (118m,217m2,27.9x7.7m,h10m) rejected: length fits but width 7.7m vs 11.9m barn, in NE building cluster (garage/classroom zone)"],
 gaps=['Complex: only barn modeled, other 12 contributing buildings not modeled','Footprint length merged (39m vs 27.4m barn), gambrel approximated steep gable+break band','Colours white/green from text, B/W photos']),
'96000546':dict(slug='missoula',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1.5,materials='brick residence, stone foundation, cedar shingle',roof='front gable + hipped wing/porch',style='Folk Victorian gable-and-wing',features='5185 Old Marshall Grade Rd, brick house + tool shed 40x16 + garage 18x12 + granary 32x16, subdivision S in 1996',quotes=['irregular-shaped, one and one-half story, folk Victorian, gable-and-wing, brick residence','used to be farm acreage is subdivided into residential lots']),
 rej=["Nearest c758dd7c/0141884f/45055c6c (105-110m,600-642m2) rejected: OSM subdivision townhouse polygons containing 4616-4642 Prairieview Way / Waterside Dr addresses, not farmhouse",
      "No 5185 Old Marshall Grade Road address point in 1km envelope (phase1b keyword search); no unaddressed brick-house-scale footprint N of subdivision within 450m converges; forcing subdivision polygon would fabricate siting. Held unmatched, no model"],
 gaps=['Held unmatched; verify extant/demolished and parcel address in field/OSM before GERS assignment'],
 held='No defensible footprint in latest Overture 2026-12-16.0: nearest are 600m2+ Prairieview/Waterside subdivision polygons, no 5185 Old Marshall Grade address point in 1km envelope. Held unmatched census entry, no model file.'),
'80002426':dict(slug='missoula',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=2,materials='red brick 14in cavity walls, native stone foundation',roof='steep gable wood shingle, 3 brick chimneys',style='1883 farmhouse T-plan',features='head 18x33ft + leg 31x18.5ft (~110m2), bay window, wood porch 7x32ft, pediment window heads',quotes=['sturdy red brick house that he built in 1883','basic plan of the building is a T-shape']),
 rej=["Nearest 41782962 (46m,279m2, contains 2215 Tipperary Way) and 748bfbb1 (66m,417m2,2201 Tipperary) rejected: subdivision houses 2.5-4x T-plan farmhouse area, addressed Tipperary Way",
      "0936995a (81m,267m2 unaddressed) and small 135464ae/96237e3e sheds rejected scale/shape; Mullan Road addresses 385m+ S in envelope, none converges with farmhouse. Held unmatched, no model"],
 gaps=['Held unmatched; verify extant/demolished (subdivision over farm) in field/OSM'],
 held='No defensible footprint in latest Overture 2026-12-16.0: candidates are 247-417m2 Tipperary Way subdivision houses vs ~110m2 T-plan brick farmhouse. Held unmatched census entry, no model file.'),
'100002041':dict(slug='missoula',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories='cab on 20ft tower',materials='wood frame drop siding, glass ribbon, log tower concrete footings',roof='pyramidal cedar shingle',style='1931 L-4 lookout 14x14ft',features='5 nine-light windows/wall (4+door E), catwalk, log stair SW, pit toilet 110ft SE noncontributing',quotes=['14 ft. by 14 ft. wood frame building with a pyramidal roof built atop a 20 foot-high, log tower']),
 rej=["Nearest 4c7ce58e (155m,39m2,7.8x4.9m, 3073/3071 Double Arrow Lookout Road at edge) rejected: addressed roadside building NW, 2x cab area, not 14x14ft cab/tower at NRHP point",
      "72b1869b (294m,40m2) and Moss Rock houses 415m+ rejected; lookout tower has no footprint in latest Overture. Held unmatched, no model. Photos PDF is placeholder PNG; photos embedded in Text PDF viewed"],
 gaps=['Held unmatched; needs OSM tower footprint added before GERS assignment'],
 held='No defensible footprint in latest Overture 2026-12-16.0: nearest 4c7ce58e 155m addressed 3073 Double Arrow Lookout Road, lookout cab/tower absent. Held unmatched census entry, no model file.'),
'70000362':dict(slug='ravalli',gers='f4973c5b-cb7e-4753-aeac-a1a27dc37354',status='finished',eave=3.9,total=6.3,
 scores=dict(massingRoof=3.5,openingsBays=3.5,features=3,materials=3.5,footprintFit=3.5),
 ev=dict(stories=1,materials='brick, raised stone basement',roof='low hip wide eaves',style='1894 school converted laboratory/museum',features='long rectangle 2.7:1 in photos, 5-6 windows long side, door near end steps, Ricketts Memorial Museum',quotes=['Brick structure (see attached) school, converted to laboratory','originally constructed in 1894 and used as a schoolhouse']),
 rej=["Recheck of prior thin/ambiguous screen: f4973c5b (36m,309m2,28.6x10.6m=2.7:1, 82 Ricketts Road at edge) accepted assumptive: proportions match photo long brick school/lab, nearest candidate, Ricketts Road convergence",
      "8a21c867 Hamilton Players (45m,513m2,28x19m, contains Hamilton Playhouse + 100 Ricketts Road) rejected: theatre-scale playhouse, proportions 1.5:1 vs photo 2.7:1",
      "071ac864/653484c3/0da4631f Ricketts houses rejected addressed 110/81/101, farther, house plans"],
 gaps=['Assumptive: thin nomination, no lab name/address point on footprint; verify 82 Ricketts identity in field/OSM','Interior museum exhibits not modeled','Colours brick/stone from text, B/W photos']),
'70000363':dict(slug='ravalli',gers='8d815eeb-565f-4633-8eb0-bcac10ce50dd',status='finished',eave=3.3,total=3.65,
 scores=dict(massingRoof=3.5,openingsBays=3.5,features=3,materials=3.5,footprintFit=3.5),
 ev=dict(stories=1,materials='adobe brick (replacing logs 1857-60)',roof='low flat/shed, parapet',style='adobe trading fort east wing',features='only east wing remains: Owen quarters/office/library + dormitory, many doors/windows, bastions/walls/west barracks gone',quotes=['Only the east wing of the fort remains today','adobe bricks replacing the original logs']),
 rej=["8d815eeb (46m,182m2,27x6.6m long range, contains 99 Fort Owen Ranch Road, Fort Owen State Park place 12m) accepted assumptive as east barracks: long low range proportions match HABS photo",
      "0a2d2b39 (43m,55m2 S end) rejected well-house/bastion scale; fbbfbbd6/25bfe2e0 (60-63m, contains 100 Fort Owen Ranch Road, Summit Career Center) rejected modern campus buildings E"],
 gaps=['Assumptive east-wing identification; reconstructed walls/bastions not modeled','Roof form approximated low flat/parapet from photos','Adobe colour from text/photos B/W']),
'100002298':dict(slug='ravalli',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories='cab on 10ft tower',materials='wood drop siding, glass, log tower concrete footings, green paint in photos',roof='pyramidal cedar shingle metal ridge caps',style='1939 L-4 Readicut lookout 14x14ft',features='5 nine-light/wall, shutters, catwalk, stair NE, outhouse 185ft N noncontributing',quotes=['14-foot by 14-foot wood frame lookout cab with a pyramidal roof built atop a 10-foot high log tower']),
 rej=["0 buildings in 1km envelope in latest Overture; Medicine Point Lookout place point 223m from NRHP point has no footprint. Held unmatched, no model. Photos PDF placeholder PNG; photos in Text PDF viewed"],
 gaps=['Held unmatched; needs OSM tower footprint added'],
 held='No building footprint in latest Overture 2026-12-16.0 1km envelope (0 buildings); place point 223m away. Held unmatched census entry, no model file.'),
'90000990':dict(slug='sanders',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1.5,materials='log square notch, mortar/split-pole chinking, concrete foundation',roof='steep gable wood shingle, shingled gable ends, brick chimney',style='1908 guard station office/dwelling',features='shed porches front NE + rear SW, 2/2 windows, barns gone (foundation), outhouse noncontributing',quotes=['one and one-half story, log bearing building with a rectangular floor plan with porches']),
 rej=["Nearest 5f0132fe (318m,61m2, contains 54 Lower East Fork Road) rejected addressed house NW; 7a4a8286 (506m,211m2,38 Lower East Fork) rejected. Guard station footprint absent in latest Overture. Held unmatched, no model"],
 gaps=['Held unmatched; needs OSM footprint/field verification on Bull River floodplain'],
 held='No defensible footprint in latest Overture 2026-12-16.0: nearest 318m addressed 54 Lower East Fork Road. Held unmatched census entry, no model file.'),
'74001096':dict(slug='granite',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=3,materials='granite foundation/first floor, red brick upper, granite trim, cast-iron/wood front',roof='mansard sheet metal (main hall fallen in), lodge roof remains',style='1890 miners union hall 98x48ft ruin',features='faces north into mountain, main hall 18ft ceiling stage, lodge 30x44ft, shell remains',quotes=['three-story masonry structure','overall dimensions are approximately 98 feet by 48 feet']),
 rej=["Miners Union Hall place point 43m from NRHP point but no footprint there; nearest 86019fc5 (136m,60m2) rejected 1/7 of 437m2 hall, other Granite ghost-town buildings 237m+ rejected. Ruin walls absent in latest Overture. Held unmatched, no model"],
 gaps=['Held unmatched; needs OSM ruin footprint added (98x48ft) before sculpt'],
 held='No defensible footprint in latest Overture 2026-12-16.0: place point 43m away, nearest building 136m/60m2 vs 98x48ft/437m2 hall ruin. Held unmatched census entry, no model file.'),
'97000253':dict(slug='mineral',gers='ea16349d-f215-428b-a0e4-2ee1abc7eb04',status='finished',eave=7.6,total=18.0,
 scores=dict(massingRoof=3,openingsBays=3.5,features=3.5,materials=3.5,footprintFit=3),
 ev=dict(stories=2.5,materials='brick, concrete daylight basement, stone lintels',roof='low hip asphalt, hipped dormers all elevations',style='Colonial Revival school 1915',features='central west entry/bell tower frame belfry pyramidal roof finial, symmetrical 1/1 segmental arches, 1925 gym annex, 1947 classroom addition, boiler house rear',quotes=['raised 2.5-story brick building','central entry/bell tower with frame belfry dominates the front facade']),
 rej=["Queue point lon -108.89012 is digit error (empty envelope, 0 buildings); corrected lon -114.89012 (River Street Superior, lat unchanged) envelope: ea16349d (7m,2131m2 complex, contains 100/150 River Street) accepted, identity certain",
      "e198e584 (31m,633m2,105 Cedar/116 2nd Ave E) and River St houses W rejected addressed neighbours; footprint is merged main+1925 gym+1947 addition complex, footprint-fit 3/5 labelled, zones simplified"],
 gaps=['Merged complex footprint; main/gym/1947 zones simplified to single hip mass + tower/dormers','Web lon corrected -114.89012, queue lon retained in metadata','Boiler house not separately modeled']),
'85000994':dict(slug='jefferson',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=3.5,materials='red brick, granite basement/trim, copper cornice',roof='slightly pitched gable+hip, pedimented gables, hipped pavilions',style='Italianate/Renaissance Revival 1898, 70x120ft',features='arched windows hood molds, belt courses, loggia over entry, granite T stair, lunettes',quotes=['three and one half stories tall, with 70x120 maximum dimensions','melds Italianate and Renaissance Revival features']),
 rej=["Nearest 37eaa086 (254m,48m2) and all 16 buildings within 700m are house-scale Cattle Drive/Old Highway 91; no 780m2-max asylum footprint in 1km envelope, NRHP point in open ground N of Boulder campus. Held unmatched, no model; do not chase beyond envelope without corrected point evidence"],
 gaps=['Held unmatched; needs corrected campus point/OSM verification in Boulder'],
 held='No defensible footprint in latest Overture 2026-12-16.0 1km envelope: nearest 254m/48m2 house vs 70x120ft asylum. Held unmatched census entry, no model file.'),
'84002452':dict(slug='cascade',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1,materials='hand-hewn log half-dovetail, clapboard front/steeple, painted white',roof='gable log purlins exposed rafter ends, bell tower pyramidal+cross',style='1875 mission log church',features='addition nearly doubled size, 2 6/6 windows N+S, east bell tower/vestibule, cemetery 0.25mi W discontiguous',quotes=['one story, rectangular, hand-hewn log structure','free-standing bell tower was attached to the front (east) of the church']),
 rej=["St Peter's Mission place point 39m from NRHP point but no church footprint there; nearest 98a8f48f (211m,203m2) / 41b9afed (223m,74m2,10.8x6.9m) NE ranch cluster rejected: 180m+ from place point, opera house/ranch buildings zone, forcing would fabricate siting",
      "d3bd57a6/39a03691 N ruins/ranch and Mission Road addressed buildings rejected. Held unmatched, no model"],
 gaps=['Held unmatched; needs OSM church footprint at place point'],
 held='No defensible footprint in latest Overture 2026-12-16.0: place point 39m from NRHP point with no footprint, nearest buildings 211m+ NE ranch cluster. Held unmatched census entry, no model file.'),
'01001014':dict(slug='broadwater',gers='5071a1b4-d695-4709-8598-61ac5a2d4baa',status='finished',eave=2.65,total=5.3,
 scores=dict(massingRoof=4,openingsBays=3.5,features=3.5,materials=4,footprintFit=3.5),
 ev=dict(stories=1,materials='unpeeled log V-notch, lime/mud chinking, fieldstone/concrete foundation',roof='gable double roof sod+cedar shingle, dormer middle room',style='1895 log cabin guard station 46x14.5ft',features='3 rooms, S doors/windows, E window, telephone box, stovepipes; tack shed 15x18ft contributing not modeled',quotes=['one-story log building measuring 46 by 14 6 in plan dimension','double-roof design']),
 rej=["5071a1b4 (204m,75.5m2,14.4x5.2m vs cabin 14x4.4m) accepted assumptive pair with a83a9833 tack shed (213m,25.6m2 vs 15x18ft=25.1m2): only 2 buildings in 1km envelope, size pair convergence, NRHP point offset W",
      "No competing candidate in envelope"],
 gaps=['Assumptive pair identification, point offset 204m; verify in field/OSM','Tack shed/woodshed/outhouse not modeled','Log notch detail suggested by courses']),
}
county_names={'missoula':'Missoula','ravalli':'Ravalli','sanders':'Sanders','granite':'Granite','mineral':'Mineral','jefferson':'Jefferson','cascade':'Cascade','broadwater':'Broadwater'}
by_slug={}
for ref,info in INFO.items(): by_slug.setdefault(info['slug'],[]).append(ref)
for slug,refs in by_slug.items():
    idx_path=ROOT/f'models/montana/{slug}/index.yaml'
    idx=yaml.safe_load(open(idx_path))
    for ref in refs:
        info=INFO[ref]; rec=phase['records'][ref]; q=rec['queue']
        gers=info['gers']; key=gers or f'unmatched-{ref}'
        if key in idx['models']: print('skip existing',slug,key); continue
        if any(ref in (e.get('nrhpRefs') or []) for e in idx['models'].values()): print('skip ref in index',ref); continue
        cand=next((c for c in rec['candidates'] if c['gers']==gers),None) or next((c for c in phaseb['records'].get(ref,{}).get('buildingsWithin700',[]) if c['gers']==gers),None)
        pool=rec['candidates'] or phaseb['records'].get(ref,{}).get('buildingsWithin700',[])
        top5=[{k:c.get(k) for k in ('gers','distanceM','areaM2','widthM','depthM','height','name','names','sources','geometry','nearAddresses','nearPlaces','alreadyInIndexCounty')} for c in pool[:5]]
        held=info['status']=='held'
        model_path=f"models/montana/{slug}/models-by-gers/{gers}.gltf" if gers else None
        data=(ROOT/model_path).read_bytes() if gers and (ROOT/model_path).exists() else None
        sha=hashlib.sha256(data).hexdigest() if data else None
        entry={'gersId':gers,'nrhpRefs':[ref],'status':info['status'],'publishable':not held,
          'held':held,'heldReason':info.get('held'),'heldRefs':[ref] if held else [],'staleHeldReason':None,
          'county':county_names[slug],'countySlug':slug,'alsoInCounties':[],
          'modelFile':f'models-by-gers/{gers}.gltf' if gers else None,'modelPath':model_path,
          'bytes':len(data) if data else None,'sha256':sha,
          'web':[] if held else [{'ref':ref,'name':q['name'],'city':q['city'],'county':county_names[slug],'address':q['address'],
                   'lon':(-114.89012167719997 if ref=='97000253' else q['lon']),'lat':q['lat'],'gers':gers,'manual':True,'assumptive':True,
                   'eave':info['eave'],'total':info['total'],'bytes':len(data),'path':model_path,'iterations':3,
                   'gaps':info['gaps'],'materials':{'text':q['nominationTextUrl'],'photos':q['nominationPhotosUrl'],'asset':q['nrhpUrl']}}],
          'metadata':{
            'nrhp':{'ref':ref,'name':q['name'],'category':'building','address':q['address'],'city':q['city'],'county':county_names[slug],'state':'Montana','lon':q['lon'],'lat':q['lat'],'listed':q.get('certDate'),'description':q.get('description'),'contributingBuildings':q.get('contributingBuildings'),
                    'nominationTextUrl':q['nominationTextUrl'],'nominationPhotosUrl':q['nominationPhotosUrl'],'nrhpUrl':q['nrhpUrl']},
            'match':{'status':'unmatched' if gers is None else 'matched','gers':gers,'tier':q.get('tier'),'queueScore':q.get('score'),
                     'distanceM':cand['distanceM'] if cand else None,'areaM2':cand['areaM2'] if cand else None,
                     'assumptive':True,'evidence':info['rej'],'candidates':top5,
                     'overtureRelease':phase['release'],'bounds':rec['envelope1km'],'expansionM':1000},
            'evidence':{**info['ev'],'materialsLinks':[q['nominationTextUrl'],q['nominationPhotosUrl'],q['nrhpUrl']],
                        'cache':[f'conflation/tierc-t3/cache/{ref}-Text.pdf',f'conflation/tierc-t3/cache/{ref}-Photos.pdf'],
                        'label':None,'readViewed':'Section 7/inventory text read (pdftotext) + photo pages viewed (pdftoppm) 2026-12-28'},
            'model':{'status':info['status'],'file':model_path,'bytes':len(data) if data else None,'sha256':sha,
                     'iterations':3 if gers else 0,'eaveHeightM':info['eave'],'totalHeightM':info['total'],
                     'script':f'pipeline/manual/{ref}.py' if gers else None,'review':f'pipeline/manual-review/{ref}-REVIEW.md',
                     'reviewer':'same-agent critical judge second/third pass (depth 2/2, cannot spawn separate reviewer; NOT independent review)',
                     'scores':info['scores'],'gaps':info['gaps']},
            'provenance':{'method':'Tier C tranche 3 WEST 2026-12-28: per-target NRHP point +1km envelopes, latest Overture via STAC range-read (buildings/addresses/places), candidate rejection/reassignment; MANUAL bespoke from nomination text read + photos viewed, rooted in latest Overture footprint, render-vs-photo iteration x3 incl same-agent critical judge; no generic generator, no photo textures' if gers else 'Tier C tranche 3 WEST 2026-12-28: per-target +1km envelope, latest Overture via STAC, candidate rejection; held unmatched, no sculpt (footprint not defensible)',
                          'phase1':'conflation/tierc-t3/phase1.json','overtureRelease':phase['release'],
                          'renders':[f'pipeline/manual-review/{ref}-render{i}.png' for i in (1,2,3)] if gers else []}}}
        idx['models'][key]=entry
        print('added',slug,ref,info['status'],len(data) if data else None)
        # REVIEW.md
        scores=info['scores']; mean=round(sum(scores.values())/len(scores),2)
        iter_lines=(['render1 initial sculpt from text/photos, rooted in chosen footprint',
                     'render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)',
                     'render3 JUDGE same-agent: re-render vs photo viewpoint, scores below'] if gers else
                    ['No sculpt: footprint not defensible in latest Overture, forcing candidate would fabricate siting/form'])
        lines=[f"# {ref} {q['name']} — REVIEW (Tier C tranche 3 WEST 2026-12-28)","",
          f"Match: {entry['metadata']['match']['status']} GERS {gers} assumptive=True tier {q.get('tier')} distanceM {entry['metadata']['match']['distanceM']}",
          "Evidence: "+"; ".join(info['rej']),"",
          f"Nomination: {q['nominationTextUrl']} | {q['nominationPhotosUrl']} (cache conflation/tierc-t3/cache/{ref}-*.pdf, text read, photos viewed)","",
          "## Iterations"]+[f"- {x}" for x in iter_lines]+["",
          "## Critical judge (same-agent second/third pass, depth limit — NOT independent review)",
          f"Scores /5: {scores} mean {mean}. Footprint-fit >=2.5 required to publish.",
          "","## Gaps"]+[f"- {x}" for x in info['gaps']]+["",
          f"Result: {info['status']}"+(f" {model_path} bytes={len(data)} sha256={sha}" if data and not held else f" — {info.get('held')}")]
        (ROOT/f'pipeline/manual-review/{ref}-REVIEW.md').write_text("\n".join(lines)+"\n")
    idx['overtureLatest']=phase['release']
    idx['pipelineChurnTierCT3West']={'date':'2026-12-28','refs':refs,'expansionM':1000,'crs':'WGS84; metric EPSG:32612','phase1':'conflation/tierc-t3/phase1.json','phase1b':'conflation/tierc-t3/phase1b.json'}
    models=idx['models']
    idx['counts']={'entries':len(models),'finished':sum(e['status']=='finished' for e in models.values()),
     'held':sum(e['status']=='held' for e in models.values()),'queued':sum(e['status']=='queued' for e in models.values()),
     'publishableRefs':sum(len(e.get('web') or []) or (len(e['nrhpRefs']) if e['publishable'] else 0) for e in models.values())}
    with open(idx_path,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
    print(slug,idx['counts'])
