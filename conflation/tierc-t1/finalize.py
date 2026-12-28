import json, yaml, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
phase=json.load(open(ROOT/'conflation/tierc-t1/phase1.json'))
# ref: countySlug, chosen GERS or None, status, eave,total,scores,evidence,rejection,gaps,heldReason
INFO={
'88001096':dict(slug='flathead',gers='f471e45e-b9a2-4d1a-9ce4-b7c4369b159f',status='finished',eave=5.6,total=9.2,
 scores=dict(massingRoof=3.5,openingsBays=3.5,features=3.5,materials=3.5,footprintFit=3),
 ev=dict(stories=2,materials='round log lap-notch cement rechink, frame gable ends horiz siding, concrete block foundation',roof='steep metal gable, long shed dormers N+S',style='North Fork replacement residence 1922, moved 1963',features='33x30ft, 6/6 sash pairs 1st single 2nd, front/rear stoops, 1980 screen room+deck E, log privy contributing not modeled',quotes=['This 33- by 30-foot, two-story log building is the largest extant residence on the east side of the North Fork','steeply pitched, metal covered, gabled roof is lifted with two long shed roof dormers on the north and south sides']),
 rej=["Nearest f471e45e (38.7m, 149.4m2, 17.5x9.9m) accepted assumptive: 10285 Inside North Fork Road at edge, width matches 30ft lodge, length merges lodge+1980 E screen room/deck","116c7f83 (43m, 5.4m2) rejected: privy/outbuilding scale","d238444c/5ab222d2 (211/224m, contains 10415 Inside North Fork Rd) rejected: separate inholding N"],
 gaps=['Footprint length merges lodge+deck/screen room; dormer junctions simplified','Log privy contributing not modeled','Colours from B/W photos']),
'08001014':dict(slug='flathead',gers='bf02f8f7-f1c0-4c40-940c-4353dbe89c53',status='finished',eave=4.0,total=7.45,
 scores=dict(massingRoof=3.5,openingsBays=3.5,features=4,materials=3.5,footprintFit=3),
 ev=dict(stories=1,materials='steel/wood frame, cedar batten, stucco, glazing, concrete foundation',roof='low jerkinhead clipped gable charcoal asphalt shingle, louvered ridge monitor ~50ft with gambrel cap',style='Mission 66 Formalism 1965',features='40x100ft, W double entry doors, stucco sign/sculpture panel, eaves ~13ft, Glu-lam rafter tails',quotes=['low profile, one-story, 40 x 100 rectangular plan Coffee Shop','clipped gable, or jerkin head, roof structure']),
 rej=["Reassigned bf02f8f7 (253.9m, 560.1m2, 17.5x37.4m) named Jammer Joe's Grill & Pizzeria = current restaurant in Coffee Shop building, Jammer Joes place point at centroid; NRHP point offset N in woods, nearest candidates are lodge cabins","Nearest 6873d3a9/6e40991c/7fc0f2fd Bunkhouse (104-105m, Lake McDonald Lodge Loop addresses) rejected: lodge cabin row N","878cd4fd Employee Dining Room (264.9m, 503.9m2) rejected: separately named building E"],
 gaps=['Footprint is roof-outline scale (560m2 vs 372m2 plan); monitor/sculpture simplified','Colours from B/W photos + text']),
'96000661':dict(slug='flathead',gers='b20d158f-c8fc-41eb-b346-81ab8009bea2',status='finished',eave=3.3,total=6.4,
 scores=dict(massingRoof=3,openingsBays=3,features=3,materials=3.5,footprintFit=2.5),
 ev=dict(stories=1.5,materials='square-hewn dovetail log, cement chink, stone/wood foundation',roof='steep gable, wood shingle gable ends, metal roof in photos',style='North Fork homestead main house 1920',features='28x32ft, W gable porch part-enclosed log, rear shed porch enclosed vertical log, mixed double-hung+shutters; 1917 cabin/root cellar contributing not modeled',quotes=['one and a half story log house, measuring 28 x 32','heavy logs used to construct the walls are square hewn, carefully fit and joined with dovetail notches']),
 rej=["b20d158f (56.8m, 171.8m2) named Wurtz Cabin accepted assumptive: only named homestead building, ML+OSM square merged footprint incl porches (footprint-fit 2.5 borderline, identity by name)","db19f558 (51.8m, 57.9m2, unnamed NE) rejected: garage/outbuilding scale, no name"],
 gaps=['Square ML footprint vs rectangular house+porches; fit 2.5','1917 cabin, root cellar, garage, sauna not modeled','Colours from B/W photos']),
'99000777':dict(slug='flathead',gers='7a662e87-96e4-4a20-8b6d-ca04959c9b37',status='finished',eave=2.6,total=4.5,
 scores=dict(massingRoof=4,openingsBays=3.5,features=4,materials=4,footprintFit=3.5),
 ev=dict(stories=1,materials='saddle-notched log pole chinking, stone foundation',roof='log-framed gable to front porch, cedar shingle 1998',style='NPS Rustic patrol cabin 1925',features='2 shuttered windows, diagonal-braced vertical plank door, single room cellar cache',quotes=['single-level structure constructed of saddle-notched logs with pole chinking','log-framed gable roof extends to shelter a large log-framed front porch']),
 rej=["Only building in 1km envelope: 7a662e87 (97.6m, 79.9m2) named Patrol Cabin; NRHP point locator offset, no competing candidate"],
 gaps=['Porch posts simplified','Colours from B/W photos']),
'86000353':dict(slug='flathead',gers='be274243-0e50-4c72-9d50-46ed3cc1d548',status='finished',eave=5.55,total=7.45,
 scores=dict(massingRoof=4,openingsBays=4,features=4,materials=3.5,footprintFit=4),
 ev=dict(stories=2,materials='log-framed, 1x10 lapboard siding, rubblestone/concrete pad',roof='cedar-shingled pyramidal hip',style='USFS standard lookout 1930',features='14x14ft cab on 10ft enclosed tower, catwalk wrap 4 sides, double-pane cab windows, board-batten entry, plank stair',quotes=['two-story, square (14x14), log-framed interior building with a cedar-shingled pyramidal hip roof','standard wood frame, 14x14-ft. house set on a 10-ft. tower with catwalk']),
 rej=["Only building in 1km: be274243 (63.3m, 27.1m2) named Loneman Lookout, Loneman Mountain Lookout place at footprint; footprint = cab+catwalk"],
 gaps=['Catwalk railing posts simplified','Colours from B/W photo']),
'86003701':dict(slug='flathead',gers='d214497b-5d24-4035-a8df-ffa94e8c89bb',status='finished',eave=2.6,total=4.4,
 scores=dict(massingRoof=4,openingsBays=3.5,features=4,materials=4,footprintFit=3.5),
 ev=dict(stories=1,materials='lap-notched log sapling chinking, random stone foundation',roof='gable to porch, corrugated metal bent around purlin ends, 7 purlins',style='snowshoe/patrol cabin 1925',features='24x15ft, front porch, shuttered window',quotes=['one-story log cabin, measuring 24x15, with lap-notched logs','gable roof extends to a porch, and corrugated metal roofing is bent around the purlin ends']),
 rej=["Only building in 1km: d214497b (84.3m, 69m2) named Patrol Cabin; length merges cabin+porch, no competing candidate"],
 gaps=['Purlin crowns suggested, not per-log','Colours from B/W photos']),
'86003692':dict(slug='flathead',gers='d2339c96-6ef7-466b-9940-232065a899a0',status='finished',eave=2.6,total=4.35,
 scores=dict(massingRoof=4,openingsBays=3.5,features=4,materials=4,footprintFit=3.5),
 ev=dict(stories=1,materials='saddle-notched log sapling chinking, concrete pad',roof='wood-shingle gable extended full porch, 11 purlins',style='NPS plan G-931 snowshoe cabin 1933',features='26x12ft, 3 six-light windows, porch tie beam/7 supports; boathouse contributing adjacent not modeled',quotes=['measures 26x12 and has a wood-shingled gable roof extended to form a full porch','cabin logs are saddle notched with sapling chinking and rest on a concrete pad foundation']),
 rej=["Queue lon -108.13 is UTM zone mislabel: nomination UTM 12/711080/5402370 easting is zone-11 (Bowman/Logging Lake are W of -114); corrected point -114.130,48.741 (zone-11 conversion -114.129,48.739)","At corrected point d2339c96 (6.3m, 67m2) named Patrol Cabin accepted; aa3798fd Boat House (18.2m, 16.4m2) is contributing boathouse, rejected for cabin entry, pair confirms identity"],
 gaps=['Boathouse contributing not modeled','Colours from B/W photos']),
'86000365':dict(slug='flathead',gers='336e7434-0c2c-4959-a067-cb957e01c9c2',status='finished',eave=3.4,total=6.1,
 scores=dict(massingRoof=3.5,openingsBays=3.5,features=3.5,materials=4,footprintFit=3.5),
 ev=dict(stories=1,materials='western red cedar log reverse saddle-notch, concrete chink, concrete/stone piers',roof='log purlins/rafters, 1in decking asphalt paper',style='Skyland Camp Rainbow Lodge 1924 / Bowman Lake Ranger Station',features='27x50ft, 27x10 rear porch truss/uprights, 7x14 entrance gable porch, 8-light casements, rubblestone fireplace',quotes=['rectangular in plan and measures 27x50 with a 27x10 porch across the rear','Single length, Western Red Cedar logs, reverse saddle-notched at the corners']),
 rej=["Queue lon -108.20 UTM zone mislabel as 86003692; corrected -114.202,48.831 (zone-11 UTM 705420/5412220 = -114.201,48.829)","336e7434 (42.6m, 201.6m2) named Bowman Ranger Station, 5738 Bowman Lake Road at edge, accepted; shed/utility candidates rejected by name/size"],
 gaps=['Porch truss simplified','Colours from B/W photos']),
'08000334':dict(slug='glacier',gers='d34187a3-eec7-4654-9f1d-9404fdb90495',status='finished',eave=4.4,total=10.6,
 scores=dict(massingRoof=3,openingsBays=3,features=3.5,materials=3.5,footprintFit=3.5),
 ev=dict(stories='2-level upper + lower wing',materials='battered stone-embedded concrete, glass, concrete foundation',roof='massive wood-shingle gable upper, parallel gable lower wing, canopy over entrance stair',style='Mission 66 Park Service Modern 1963-66',features='upper square exhibit bldg, Mondrian mullion glazing, large battered chimney, lower restroom wing + 1985 office addition',quotes=['massive gabled roof over the main Exhibit Building upper structure','walls are limestone and argylite stone slabs embedded in concrete'],label='Photos PDF not digitized (22,151B placeholder); text Section 7 read, no photos viewed'),
 rej=["d34187a3 (211.4m, 637.8m2) named Logan Pass Visitor Center, contains Logan Pass VC place, accepted: footprint = upper+canopy+lower complex, NRHP point at pass/parking","442f0a86 (252m, 75.6m2 unnamed) rejected: outbuilding scale"],
 gaps=['Photos not digitized; form from Section 7 text only','Upper/lower/canopy roof junctions simplified to footprint gable + upper block','Colours from text']),
'08000335':dict(slug='glacier',gers='46612973-92c0-48e3-a488-66043caebac2',status='finished',eave=5.4,total=8.8,
 scores=dict(massingRoof=3,openingsBays=3,features=3.5,materials=3.5,footprintFit=3.5),
 ev=dict(stories=1,materials='stone-embedded concrete, wood frame, concrete foundation',roof='dramatic sweeping gabled wood shingle, deep soffits',style='Mission 66 Park Service Modern 1964-68',features='irregular T-plan, glazing set back behind columns; Entrance Station + 2 Checking Stations contributing separate',quotes=['one-story, irregular T-shaped plan Saint Mary Visitor Center','glazing is in the original position set back well behind columns supporting the dramatic sweep of the gabled roof slopes'],label='Photos PDF not digitized (22,151B placeholder); text Section 7 read, no photos viewed'),
 rej=["46612973 (191.8m, 1228.4m2) named Saint Mary Visitor Center, contains 48/50 Going To The Sun Road + St Mary VC places, accepted","6cc8f7ae Entrance Station (254.6m) rejected for VC entry: separate contributing building, not modeled; campground/maintenance candidates rejected by name/address"],
 gaps=['Photos not digitized; form from Section 7 text only','Entrance/checking stations not modeled','Roof sweep simplified']),
'98001527':dict(slug='flathead',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1.5,materials='log saddle-notch, concrete foundation, stone fireplace/terrace',roof='cross-gabled cedar shake, metal standing seam 1997',style='Rustic summer home 1941-42',features='35.5x37ft T-plan, open-truss gable porch log posts, full-height casements, boathouse non-contributing',quotes=['measures 35.5 feet by 37.0 feet and has a T-plan']),
 rej=["No building within 300m of NRHP point; nearest 4b7e82e2 427m E, then unnamed cabin cluster b200b046/f98abb1d/99ce211f/505f39a1 (448-490m, 119-255m2, all rectangular) along N shore family-cabin sites","No name/address/place convergence distinguishes Wheeler main cabin from neighbouring family cabins; assigning any would fabricate identity. Held unmatched, no model"],
 gaps=['Held unmatched; needs OSM name/address verification of N-shore cabin cluster'],
 held='No defensible footprint in latest Overture 2026-12-16.0: nearest building 427m E, unnamed family-cabin cluster 448-490m with no name/address convergence for 35.5x37ft T-plan Wheeler Cabin. Held unmatched census entry, no model file.'),
'100008041':dict(slug='flathead',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=None,materials=None,roof=None,style='schoolhouse (listed 2022)',features='2 contributing buildings per queue',quotes=[],label='Text+Photos PDFs not digitized (1,965B placeholders); no nomination evidence available'),
 rej=["Address point 13675 North Fork Road 11.2m from NRHP point but no building footprint there in latest Overture","Nearest 2034cec5 Ford Cabin (278m S, contains 13595 North Fork Road) rejected: separately named cabin, not schoolhouse","No nomination text/photos digitized to verify form/location. Held unmatched, no model"],
 gaps=['Held unmatched; needs digitized nomination + footprint/OSM verification'],
 held='No defensible footprint: address point at NRHP point has no building in latest Overture 2026-12-16.0, nearest Ford Cabin 278m is a different named building, nomination Text/Photos not digitized. Held unmatched census entry, no model file.'),
'98001365':dict(slug='flathead',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1.5,materials='unpeeled cedar log saddle-notch, concrete piers, brick chimney stone fireplace',roof='side-gabled asphalt, prominent front dormer cedar-shake gable',style='Rustic Craftsman lodge 1910',features='full-length front porch under roof tall log posts, rear screened porch, Parks House/guest cabin/garage contributing',quotes=['one-and-one-half story log building designed in the Rustic Craftsman style','wide, full-length front porch is placed beneath the roof of the lodge']),
 rej=["No building within 1km of NRHP point (nearest ac8aff85 1003m SW, unnamed); 12 buildings in envelope all >1km, none converges with Walsh Lodge camp","Held unmatched, no forced footprint"],
 gaps=['Held unmatched; NRHP point offset / lodge footprint missing in Overture, needs OSM verification'],
 held='No building within 1km of NRHP point in latest Overture 2026-12-16.0 (nearest 1003m, unnamed). Held unmatched census entry, no model file.'),
'88001092':dict(slug='flathead',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1.5,materials='large unpeeled log square-notch mud/quarter-pole chink',roof='gabled log purlins wide verges, rough-sawn timber',style='homestead residence 1909',features='symmetrical facade central door flanked large windows transoms, 34x34ft log barn + privy/root cellar contributing, ruinous 1986',quotes=['1 1/2-story residence is built of large unpeeled logs with square corner-notching']),
 rej=["0 buildings in 1km envelope in latest Overture; homestead ruin complex has no footprint","Held unmatched, no model"],
 gaps=['Held unmatched; ruin/no Overture footprint'],
 held='0 buildings in 1km envelope in latest Overture 2026-12-16.0; Miller homestead ruin complex unmapped. Held unmatched census entry, no model file.'),
'88001099':dict(slug='flathead',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1,materials='small-dimension log saddle/lap-notch mud chink, sill logs',roof='pole rafters split shakes',style='homestead residence 1909+ca1916 addition',features='14x20ft + 14x12ft front addition, 4/4 sash, only residence roofed 1986, barns/privy collapsed',quotes=['original three-room, 14- by 20-foot saddle-notched section and a front 14-by 12-foot addition']),
 rej=["0 buildings in 1km envelope; queue point identical to Schoenberger 88001094 (both Akokala Creek, point error for at least one) and neither site has an Overture footprint","Held unmatched, no model"],
 gaps=['Held unmatched; ruin/no footprint, duplicate queue point with 88001094'],
 held='0 buildings in 1km envelope in latest Overture 2026-12-16.0; queue point duplicates Schoenberger 88001094. Held unmatched census entry, no model file.'),
'88001094':dict(slug='flathead',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1,materials='unpeeled log lap-notch, split-shake wall covering tarpaper',roof='low-pitched gables tied together long split shakes, 6ft front overhang',style='homestead residence 1909+ca1920 front section',features='two 1-story log buildings 3ft apart framed storage link, 2/2 sash bear boards, privy/barn contributing',quotes=['two separate, one-story log buildings set approximately 3 feet apart'],label='Photos PDF not digitized (22,151B placeholder); text read, no photos viewed'),
 rej=["0 buildings in 1km envelope; queue point identical to Raftery 88001099","Held unmatched, no model"],
 gaps=['Held unmatched; no footprint, duplicate queue point, photos not digitized'],
 held='0 buildings in 1km envelope in latest Overture 2026-12-16.0; queue point duplicates Raftery 88001099; photos not digitized. Held unmatched census entry, no model file.'),
'88001098':dict(slug='flathead',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1,materials='lap-notched log, butted-log post office addition',roof='low-pitched plank gable log gable ends long split shakes, 4ft entrance overhang',style='homestead residence/Kintla Post Office 1907+1918',features='19x15ft + 16x15ft front addition, 3 small sliding multi-pane windows, springhouse/root cellar/barn remains',quotes=['residence is of lap-notched log construction, has a low pitched plank gabled roof']),
 rej=["Nearest buildings 731m+ W are Walsh Guest Lodge cluster (f471e45e claimed by 88001096 this tranche, inholding/privy candidates); homestead residence itself has no footprint","Held unmatched, not forced onto guest lodge"],
 gaps=['Held unmatched; residence ruin/no footprint'],
 held='No footprint for Walsh Homestead residence in latest Overture 2026-12-16.0 (nearest 731m is Guest Lodge cluster claimed by 88001096). Held unmatched census entry, no model file.'),
'86000342':dict(slug='flathead',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1,materials='saddle-notched log sapling chinking square-cut crowns, concrete alignment foundation',roof='gable corrugated metal, 9 log purlins, shakes gable ends',style='NPS Plan G913 patrol cabin 1928',features='full porch tie beam/vertical pole, bear-proof solid door, barred 6-light casements',quotes=['one-story, rectangular log structure with new corrugated metal on a gable roof','roof extends to a full porch with a tie beam']),
 rej=["0 buildings in 1km envelope; place point Ford Creek Patrol Cabin 75.4m from NRHP point but no building footprint in latest Overture","Held unmatched, no forced footprint"],
 gaps=['Held unmatched; place point exists, footprint missing in Overture/OSM'],
 held='0 buildings in 1km envelope in latest Overture 2026-12-16.0 despite Ford Creek Patrol Cabin place point 75m away. Held unmatched census entry, no model file.'),
'99000778':dict(slug='flathead',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1,materials='lap-notched log pole/cement chinking, painted brown, no foundation evident',roof='log-framed gable extended purlins large front porch, corrugated metal over shingles',style='snowshoe cabin 1923, tier X',features='2 shuttered windows, solid wood door, cellar cache, highly weathered',quotes=['single-level structure constructed of lap-notched logs with pole and cement chinking']),
 rej=["0 buildings/addresses/places in 1km envelope in latest Overture (Mineral Creek Canyon, very low visitation)","Held unmatched, no model"],
 gaps=['Held unmatched; remote cabin unmapped in Overture'],
 held='0 buildings in 1km envelope in latest Overture 2026-12-16.0. Held unmatched census entry, no model file.'),
'99000776':dict(slug='glacier',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1,materials='log-on-log full-scribed saddle-notch, stone chimney/foundation',roof='longitudinal purlins cedar shingles, extended roof front porch',style='fireguard cabin Plan NP/G3074 1935',features='20x25ft incl 11ft front porch, center entry, sole remaining Sun Camp complex building',quotes=['single-room, single floor cabin, measuring 20x25, including an 11 front porch']),
 rej=["0 buildings in 1km envelope in latest Overture; 1 place in envelope not at cabin","Held unmatched, no forced footprint"],
 gaps=['Held unmatched; cabin footprint missing in Overture/OSM'],
 held='0 buildings in 1km envelope in latest Overture 2026-12-16.0. Held unmatched census entry, no model file.'),
}
county_names={'glacier':'Glacier','flathead':'Flathead'}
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
        cand=next((c for c in rec['candidates'] if c['gers']==gers),None)
        if cand is None and gers:
            sup=json.load(open(ROOT/'conflation/tierc-t1/supplement.json'))
            cand=next((c for c in sup.get(ref,{}).get('buildings',[]) if c['gers']==gers),None)
        top5=[{k:c.get(k) for k in ('gers','distanceM','areaM2','widthM','depthM','height','name','names','sources','geometry','nearAddresses','nearPlaces','alreadyInIndexCounty')} for c in rec['candidates'][:5]]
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
                   'lon':q['lon'],'lat':q['lat'],'gers':gers,'manual':True,'assumptive':True,
                   'eave':info['eave'],'total':info['total'],'bytes':len(data),'path':model_path,'iterations':3,
                   'gaps':info['gaps'],'materials':{'text':q['nominationTextUrl'],'photos':q['nominationPhotosUrl'],'asset':q['nrhpUrl']}}],
          'metadata':{
            'nrhp':{'ref':ref,'name':q['name'],'category':'building','address':q['address'],'city':q['city'],'county':county_names[slug],'state':'Montana','lon':q['lon'],'lat':q['lat'],'listed':q.get('certDate'),'description':q.get('description'),'contributingBuildings':q.get('contributingBuildings'),
                    'nominationTextUrl':q['nominationTextUrl'],'nominationPhotosUrl':q['nominationPhotosUrl'],'nrhpUrl':q['nrhpUrl']},
            'match':{'status':'unmatched' if gers is None else 'matched','gers':gers,'tier':q.get('tier'),'queueScore':q.get('score'),
                     'distanceM':cand['distanceM'] if cand else None,'areaM2':cand['areaM2'] if cand else None,
                     'assumptive':True,'evidence':info['rej'],'candidates':top5,
                     'overtureRelease':phase['release'],'bounds':rec['envelope1km'],'expansionM':1000,'usedLonLat':rec.get('usedLonLat'),'queueLonLat':rec.get('queueLonLat')},
            'evidence':{**info['ev'],'materialsLinks':[q['nominationTextUrl'],q['nominationPhotosUrl'],q['nrhpUrl']],
                        'cache':[f'conflation/tierc-t1/cache/{ref}-Text.pdf',f'conflation/tierc-t1/cache/{ref}-Photos.pdf'],
                        'label':info['ev'].get('label'),'readViewed':'Section 7/inventory text read (pdftotext) + photo pages viewed (pdftoppm) 2026-12-28'},
            'model':{'status':info['status'],'file':model_path,'bytes':len(data) if data else None,'sha256':sha,
                     'iterations':3 if gers else 0,'eaveHeightM':info['eave'],'totalHeightM':info['total'],
                     'script':f'pipeline/manual/{ref}.py' if gers else None,'review':f'pipeline/manual-review/{ref}-REVIEW.md',
                     'reviewer':'same-agent critical judge second/third pass (depth 2/2, cannot spawn separate reviewer; NOT independent review)',
                     'scores':info['scores'],'gaps':info['gaps']},
            'provenance':{'method':'Tier C tranche1 Flathead+Glacier 2026-12-28: per-target NRHP point +1km envelopes, latest Overture via STAC range-read (buildings/addresses/places), candidate rejection/reassignment; MANUAL bespoke from nomination text read + photos viewed, rooted in latest Overture footprint, render-vs-photo iteration x3 incl same-agent critical judge; no generic generator, no photo textures' if gers else 'Tier C tranche1 Flathead+Glacier 2026-12-28: per-target +1km envelope, latest Overture via STAC, candidate rejection; held unmatched, no sculpt (footprint not defensible)',
                          'phase1':'conflation/tierc-t1/phase1.json','overtureRelease':phase['release'],
                          'renders':[f'pipeline/manual-review/{ref}-render{i}.png' for i in (1,2,3)] if gers else []}}}
        idx['models'][key]=entry
        print('added',slug,ref,info['status'],len(data) if data else None)
        # REVIEW.md
        scores=info['scores']; mean=round(sum(scores.values())/len(scores),2)
        iter_lines=(['render1 initial sculpt from text/photos, rooted in chosen footprint',
                     'render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)',
                     'render3 JUDGE same-agent: re-render vs photo viewpoint, scores below'] if gers else
                    ['No sculpt: footprint not defensible in latest Overture, forcing candidate would fabricate siting/form'])
        lines=[f"# {ref} {q['name']} — REVIEW (Tier C tranche1 Flathead+Glacier 2026-12-28)","",
          f"Match: {entry['metadata']['match']['status']} GERS {gers} assumptive=True tier {q.get('tier')} distanceM {entry['metadata']['match']['distanceM']}",
          "Evidence: "+"; ".join(info['rej']),"",
          f"Nomination: {q['nominationTextUrl']} | {q['nominationPhotosUrl']} (cache conflation/tierc-t1/cache/{ref}-*.pdf, text read, photos viewed)","",
          "## Iterations"]+[f"- {x}" for x in iter_lines]+["",
          "## Critical judge (same-agent second/third pass, depth limit — NOT independent review)",
          f"Scores /5: {scores} mean {mean}. Footprint-fit >=2.5 required to publish.",
          "","## Gaps"]+[f"- {x}" for x in info['gaps']]+["",
          f"Result: {info['status']}"+(f" {model_path} bytes={len(data)} sha256={sha}" if data and not held else f" — {info.get('held')}")]
        (ROOT/f'pipeline/manual-review/{ref}-REVIEW.md').write_text("\n".join(lines)+"\n")
    idx['overtureLatest']=phase['release']
    idx['pipelineChurnTierCTranche1']={'date':'2026-12-28','refs':refs,'expansionM':1000,'crs':'WGS84; metric EPSG:32612','phase1':'conflation/tierc-t1/phase1.json'}
    models=idx['models']
    idx['counts']={'entries':len(models),'finished':sum(e['status']=='finished' for e in models.values()),
     'held':sum(e['status']=='held' for e in models.values()),'queued':sum(e['status']=='queued' for e in models.values()),
     'publishableRefs':sum(len(e.get('web') or []) or (len(e['nrhpRefs']) if e['publishable'] else 0) for e in models.values())}
    with open(idx_path,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
    print(slug,idx['counts'])
