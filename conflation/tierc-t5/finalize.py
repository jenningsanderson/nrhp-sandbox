import json, yaml, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
phase=json.load(open(ROOT/'conflation/tierc-t5/phase1.json'))
phase1b=json.load(open(ROOT/'conflation/tierc-t5/phase1b.json'))
INFO={
'80002404':dict(slug='chouteau',gers='0e8a2d76-b328-45ff-8aa0-5c389cf099c1',status='finished',eave=9.4,total=19.0,
 scores=dict(massingRoof=3,openingsBays=3.5,features=3.5,materials=3.5,footprintFit=3),
 ev=dict(stories=2.5,materials='soft local brick, cut granite trim, daylight basement',roof='modified hip flat top, painted metal tower dome',style='Queen Anne 1883-84',features='62x88ft, square clock tower left front (no clock), 3 gabled bays front+sides, straight lintels 1st/arched 2nd, 2-story rear addition hip roof no rear openings',quotes=['two-and-one-half story rectangular building of soft local brick with cut granite stone trim','large square tower on the left front corner with three large gabled bays on front and the two sides','building is 62 feet by 88 feet']),
 rej=["Nearest Front St candidates 117-157m (River Market 2d0b854f, Chamber a1dcaef5 claimed Engine House, Capital Theatre, Governor's Keep) rejected named other buildings; NRHP point offset ~440m E of 1308 Franklin St",
      "Reassigned named 0e8a2d76 'Chouteau County Courthouse' (441m, 695.5m2, rotated grid polygon main+rear addition merged); places Chouteau County Clerk of Court + MSU Extension at 1308 Franklin St at building. Assumptive: polygon merges main+addition, tower/bay positions inferred"],
 gaps=['Polygon merges 62x88ft main + rear addition; roof slab longer than main block','Tower dome pyramidal approximation, 1884 pediment not lettered','Colours from B/W photos + brick text']),
'08001383':dict(slug='chouteau',gers='f79c2b2b-2712-4c88-a49f-5f8f616fd04a',status='finished',eave=3.35,total=5.55,
 scores=dict(massingRoof=4,openingsBays=4,features=3.5,materials=3.5,footprintFit=3),
 ev=dict(stories=1,materials='wood frame narrow clapboard, stone/cobblestone foundation',roof='front-gabled asphalt shingles two sections teacherage lower, exposed rafters brackets',style='Craftsman rural school 1915 Plan C1',features='52x20ft N-S, north entry flanked 1/1, sign Eagle Butte Dist 14, west ribbon 4x 6/6, south pair 2/2, east teacherage door, flagpole north ridge, cistern structure not modeled',quotes=['wood-frame, single-story rectangular schoolhouse with an attached teacherage','measures 52 feet long by 20 feet wide','west elevation of the schoolhouse has a ribbon of four window openings']),
 rej=["Named f79c2b2b 'Eagle Butte School' (212m S of NRHP point, contains 3536 Eagle Butte School Road) accepted; only building within 1km except far N/NE clusters >1km",
      "Polygon 7.8x17.8m/131m2 vs text 6.1x15.85m/97m2 oversize ~35% area, labelled; identity name+address exact, footprint-fit 3/5"],
 gaps=['Footprint oversize vs 52x20ft text','Windows plywood-covered in photos, modeled as sash per text','Cistern structure not modeled']),
'89002347':dict(slug='rosebud',gers='3ba79cb5-60d3-4407-80ba-536b6f6bae3f',status='finished',eave=3.25,total=6.05,
 scores=dict(massingRoof=3.5,openingsBays=3.5,features=4,materials=4,footprintFit=2.5),
 ev=dict(stories=1.5,materials='peeled hewn cottonwood log saddle-notched, stone foundation, white trim',roof='hip asphalt shingles, hip dormers each end pair 9-light',style='log ranch house',features='south inset veranda full length 73ft 9 log pillars, NW enclosed rear porch window band, NE clapboard garage+breezeway non-historic, 2 brick chimneys, 9/9 windows, ~3000sqft main',quotes=['1 1/2 story residence constructed of peeled, hewn cottonwood logs','primary facade faces south, and features a large inset front porch running the length of the building','Nine large evenly-spaced cottonwood logs support the roof over the porch']),
 rej=["Nearest 3ba79cb5 (62m E, L-polygon 550m2: main SW rectangle 24.4x17.3m + NE wing 12.2x12m) accepted assumptive as house+NE garage merged; 234 US Highway 12 address in north outbuilding of same cluster, outbuildings N/W per text",
      "70f3bb27 (84m W, 358m2 square) and d9510fc9 (138m W long) rejected west outbuildings/equipment shed; 7696f682 north 116m2 rejected outbuilding despite containing address point",
      "Footprint oversize vs ~3000sqft main+garage; house modeled on main rectangle, garage on NE wing, footprint-fit 2.5/5 borderline pass"],
 gaps=['Merged oversize polygon 550m2; main rectangle deeper than text floorplate','Garage wing oversize for 2-car, roof simplified','Colours from B/W photos + log text']),
'94001067':dict(slug='rosebud',gers='b12993ba-f23a-4816-a2cb-69ea10e88da4',status='finished',eave=5.55,total=5.9,
 scores=dict(massingRoof=4,openingsBays=4.5,features=4,materials=4,footprintFit=3),
 ev=dict(stories=1,materials='polychromatic brick dark red/brown light-red accents, red common sidewalls, concrete basement',roof='nearly flat, low brick parapet stepped sides rowlock cap',style='Western Commercial 1921',features='two 25ft lots 50ft east frontage, two storefront bays recessed doors display windows transoms aprons, string course + diamond brick accents',quotes=['tall-ceilinged one-story commercial brick building, constructed on two 25-foot interior lots','primary (east) facade is articulated into two single-bay commercial storefronts','bank abuts the general store to the south']),
 rej=["Nearest 56b80823 (8m, contains 305 First Avenue + USPS place, claimed by Wiley Clark & Greening Bank 94001069) rejected: east post-office polygon, not Main St row; bank entry/model on that GERS appears mis-sited -- FLAG for bank rematch, not edited in this tranche",
      "Reassigned b12993ba named 'Jersey Lilly' (95m W, 476m2) containing Jersey Lilly/Beans places at 105 Main St: polygon articulates Bookman north block 23.5m deep x 14.9m wide (49ft frontage) + bank south block 8.5x14.6m; Bookman modeled on north block only, assumptive shared polygon"],
 gaps=['Shared polygon with bank south block; split/redraw needed for clean GERS','Bank 94001069 model sits on 56b80823 USPS polygon east -- rematch flagged, untouched here','Diamond accents simplified blocks, no signage lettering']),
'05000279':dict(slug='daniels',gers='d9896f9f-1d0f-466f-9b9b-d04f15424dba',status='held',eave=3.9,total=11.7,
 scores=dict(massingRoof=3.5,openingsBays=3,features=3.5,materials=3.5,footprintFit=2),
 ev=dict(stories=2.5,materials='balloon-frame milled lumber, concrete foundation',roof='gambrel wood shingles, E shed/N hip 1916 addition, cross-gabled louvered cupola',style='banked gambrel barn 1910/1916',features='54x84ft ridge 30ft, E/W loft dormer doors+ramps, S three bays center gabled extension, N sliding door/passage/transoms, small 4-light windows',quotes=['building measures fifty-four feet wide and is eighty-four feet long','rafters soar to the ridge thirty feet above the ground','steeple-like, cross-gabled and louvered cupola']),
 rej=["Candidate d9896f9f ML rectangle 9.3x30.8m/285m2 (97m SW, contains 140 Tande Lane) sculpted for judge: length fits 84ft N-S axis but width 9.3m vs 54ft/16.5m, longitudinal ML split/partial; footprint-fit 2/5 <2.5 demoted held",
      "6ad7f5c6 (65m, 120m2 diagonal) and 2e2035c2 (101m, 156m2) rejected split/ancillary fragments; place 'LaPierre Barn' 45m E of NRHP point has no footprint"],
 gaps=['HELD footprint-fit 2/5: thin split polygon cannot contain 54ft width + E/N additions','Ramps/addition volumes omitted on narrow polygon'],
 held='ML footprint d9896f9f 9.3x30.8m/285m2 is longitudinal split/partial vs 54x84ft (16.5x25.6m) gambrel barn; identity plausible (140 Tande Lane, LaPierre Barn place 45m E of NRHP point) but footprint-fit 2/5, sculpted model held from manifest pending footprint redraw/rematch in latest Overture.'),
'93001146':dict(slug='sheridan',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1.5,materials='wood frame 4-inch clapboard, concrete basement',roof='side-gable wood shingle wide boxed eaves partial returns, shed dormers S/N',style='homestead farmhouse + outbuildings 1908-1924',features='Feature1 farmhouse NW end, south square bay balcony deck, north 1-story addition porches/garage; barn NE 130ft E, granary/sheds/garage SE, 6 contributing',quotes=['farmhouse is isolated near the northwest end of the complex','one and one-half story, wood-frame house is rectangular in plan, has a side-gable roof','barn is situated in the northeast corner of the complex']),
 rej=["Only 2 buildings in +1km envelope in latest Overture: 57d06dc0 (664m N, 41.6m2 4.4x11.3m ML) and 9b2fe0f9 (1213m SW, 190m2); neither is farmhouse+barn complex layout (house NW, barn 130ft E, outbuildings SE)",
      "Homestead buildings missing/fragmented in Overture (abandoned complex); forcing distant ML polygon would fabricate siting. Held unmatched census entry, no model file"],
 gaps=['Held unmatched; needs footprint redraw/OSM or field verification whether complex extant'],
 held='No defensible footprint in latest Overture 2026-12-16.0: only 2 ML buildings in 1km envelope, nearest 57d06dc0 664m N 41.6m2, none matches farmhouse/barn/outbuilding complex layout. Held unmatched census entry, no model file.'),
'93001147':dict(slug='sheridan',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1,materials='wood frame clapboard, concrete foundation',roof='gable wood shingle boxed eaves flared fascias, tall brick chimney east end',style='rural schoolhouse c1932',features='26x18ft main + 8x14ft gabled wing east/north teacherage+entry, south band 6x 2/2 classroom windows, west of gravel road oriented east',quotes=['one-story schoolhouse is a wood-frame gable-roofed building (26 feet east-west by 18 feet north-south)','small gabled wing (8 feet east-west by 14 feet north-south) on the east end towards the north','band of six, two-over-two double-hung windows situated on the south wall']),
 rej=["Nearest f21c66c5 418m W (23m2 shed) and cluster 477-534m W around 59 Thornwood Road (4eddc6e7 217m2, edcfcce5 28m2, abf60bfa 98m2, 44d143df 112m2) rejected: farmstead-scale polygons, none L-plan 26x18+8x14ft school (~54m2)",
      "School footprint missing at NRHP point in latest Overture; forcing farmstead candidate would fabricate identity. Held unmatched census entry, no model file"],
 gaps=['Held unmatched; needs footprint redraw/OSM or field verification, NRHP point vs 59 Thornwood farmstead offset check'],
 held='No defensible footprint in latest Overture 2026-12-16.0: nearest building 418m W, 59 Thornwood Road farmstead cluster 477-534m W none matches 26x18ft + 8x14ft wing L-plan school. Held unmatched census entry, no model file.'),
}
county_names={'chouteau':'Chouteau','rosebud':'Rosebud','daniels':'Daniels','sheridan':'Sheridan'}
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
        cand=None
        if gers:
            cand=next((c for c in phase1b[ref]['buildings']+phase1b[ref]['namedBuildings'] if c['gers']==gers),None)
        top5=[{k:c.get(k) for k in ('gers','distM','area','w','d','h','floors','name','src','centroid','geometry')} for c in phase1b[ref]['buildings'][:5]]
        if cand and all(t['gers']!=gers for t in top5):
            top5.append({k:cand.get(k) for k in ('gers','distM','area','w','d','h','floors','name','src','centroid','geometry')})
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
                   'lon':cand['centroid'][0],'lat':cand['centroid'][1],'gers':gers,'manual':True,'assumptive':True,
                   'eave':info['eave'],'total':info['total'],'bytes':len(data),'path':model_path,'iterations':3,
                   'gaps':info['gaps'],'materials':{'text':q['nominationTextUrl'],'photos':q['nominationPhotosUrl'],'asset':q['nrhpUrl']}}],
          'metadata':{
            'nrhp':{'ref':ref,'name':q['name'],'category':'building','address':q['address'],'city':q['city'],'county':county_names[slug],'state':'Montana','lon':q['lon'],'lat':q['lat'],'listed':q.get('certDate'),'description':q.get('description'),'contributingBuildings':q.get('contributingBuildings'),
                    'nominationTextUrl':q['nominationTextUrl'],'nominationPhotosUrl':q['nominationPhotosUrl'],'nrhpUrl':q['nrhpUrl']},
            'match':{'status':'unmatched' if gers is None else 'matched','gers':gers,'tier':q.get('tier'),'queueScore':q.get('score'),
                     'distanceM':cand['distM'] if cand else None,'areaM2':cand['area'] if cand else None,
                     'assumptive':True,'evidence':info['rej'],'candidates':top5,
                     'overtureRelease':phase['release'],'bounds':rec['envelope1km'],'expansionM':1000},
            'evidence':{**info['ev'],'materialsLinks':[q['nominationTextUrl'],q['nominationPhotosUrl'],q['nrhpUrl']],
                        'cache':[f'conflation/tierc-t5/cache/{ref}-Text.pdf',f'conflation/tierc-t5/cache/{ref}-Photos.pdf'],
                        'label':None,'readViewed':'Section 7/inventory text read (pdftotext) + photo pages viewed (pdftoppm sheets) 2026-12-28'},
            'model':{'status':info['status'],'file':model_path,'bytes':len(data) if data else None,'sha256':sha,
                     'iterations':3 if gers else 0,'eaveHeightM':info['eave'],'totalHeightM':info['total'],
                     'script':f'pipeline/manual/{ref}.py' if gers else None,'review':f'pipeline/manual-review/{ref}-REVIEW.md',
                     'reviewer':'same-agent critical judge second/third pass (depth 2/2, cannot spawn separate reviewer; NOT independent review)',
                     'scores':info['scores'],'gaps':info['gaps']},
            'provenance':{'method':'Tier C tranche5 east/north 2026-12-28: per-target NRHP point +1km envelopes, latest Overture via STAC range-read (buildings/addresses/places), candidate rejection/reassignment; MANUAL bespoke from nomination text read + photos viewed, rooted in latest Overture footprint, render-vs-photo iteration x3 incl same-agent critical judge; no generic generator, no photo textures' if gers else 'Tier C tranche5 east/north 2026-12-28: per-target +1km envelope, latest Overture via STAC, candidate rejection; held unmatched, no sculpt (footprint not defensible)',
                          'phase1':'conflation/tierc-t5/phase1.json','phase1b':'conflation/tierc-t5/phase1b.json','overtureRelease':phase['release'],
                          'renders':[f'pipeline/manual-review/{ref}-render{i}.png' for i in (1,2,3)] if gers else []}}}
        idx['models'][key]=entry
        print('added',slug,ref,info['status'],len(data) if data else None)
        scores=info['scores']; mean=round(sum(scores.values())/len(scores),2)
        iter_lines=(['render1 initial sculpt from text/photos, rooted in chosen footprint',
                     'render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: tower/dormer/garage/gable/azimuth)',
                     'render3 JUDGE same-agent: re-render vs photo viewpoint, scores below'] if gers else
                    ['No sculpt: footprint not defensible in latest Overture, forcing candidate would fabricate siting/form'])
        lines=[f"# {ref} {q['name']} — REVIEW (Tier C tranche5 east/north 2026-12-28)","",
          f"Match: {entry['metadata']['match']['status']} GERS {gers} assumptive=True tier {q.get('tier')} distanceM {entry['metadata']['match']['distanceM']}",
          "Evidence: "+"; ".join(info['rej']),"",
          f"Nomination: {q['nominationTextUrl']} | {q['nominationPhotosUrl']} (cache conflation/tierc-t5/cache/{ref}-*.pdf, text read, photos viewed)","",
          "## Iterations"]+[f"- {x}" for x in iter_lines]+["",
          "## Critical judge (same-agent second/third pass, depth limit — NOT independent review)",
          f"Scores /5: {scores} mean {mean}. Footprint-fit >=2.5 required to publish.",
          "","## Gaps"]+[f"- {x}" for x in info['gaps']]+["",
          f"Result: {info['status']}"+(f" {model_path} bytes={len(data)} sha256={sha}" if data and not held else f" — {info.get('held')}")]
        (ROOT/f'pipeline/manual-review/{ref}-REVIEW.md').write_text("\n".join(lines)+"\n")
    idx['overtureLatest']=phase['release']
    idx['pipelineChurnTierCT5']={'date':'2026-12-28','refs':refs,'expansionM':1000,'crs':'WGS84; metric EPSG:32612/32613 by lon','phase1':'conflation/tierc-t5/phase1.json','phase1b':'conflation/tierc-t5/phase1b.json'}
    models=idx['models']
    idx['counts']={'entries':len(models),'finished':sum(e['status']=='finished' for e in models.values()),
     'held':sum(e['status']=='held' for e in models.values()),'queued':sum(e['status']=='queued' for e in models.values()),
     'publishableRefs':sum(len(e.get('web') or []) or (len(e['nrhpRefs']) if e['publishable'] else 0) for e in models.values())}
    with open(idx_path,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
    print(slug,idx['counts'])
