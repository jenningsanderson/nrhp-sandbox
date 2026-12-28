import json, yaml, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
phase=json.load(open(ROOT/'conflation/montana-tierc-batchc/phase1.json'))
# ref: countySlug, chosen GERS or None, status, eave,total,scores,evidence,rejection,gaps,heldReason
INFO={
'95001570':dict(slug='glacier',gers='41d8eed1-ec29-4a03-bdb2-2312329001cd',status='finished',eave=3.85,total=6.35,
 scores=dict(massingRoof=3.5,openingsBays=3,features=3.5,materials=3.5,footprintFit=4),
 ev=dict(stories='1/1.5 barn',materials='wood frame, lower board-and-batten, upper wide lapped boards, concrete foundation',roof='gable+catslide NE+shed extension, wood shingles, wide eaves exposed rafter/purlin',style='NPS Rustic 1938',features='Z-brace plank doors ground+hayloft front/rear, 6-light casements, shed overhang S gable, feeder lean-to; bunkhouse contributing #2 not modeled',quotes=['barn is a combination one-story/one-and-one-half story, irregularly shaped wood-frame building','lower walls are board and batten, while the upper walls are covered with wide lapped boards']),
 rej=["Nearest 41d8eed1 (49.5m, 156.2m2, irregular 13x15m) accepted: Overture name 'Barn', contains 35 Many Glacier Concession Barn Road; irregular plan matches text irregular barn+catslide+shed",
      "3cae4f45 Residence (98.8m, contains place Many Glacier Bunkhouse + 27 Barn Rd) and defe2b84 Bunkhouse (102m, 29 Barn Rd) rejected for barn entry: bunkhouse/concession buildings NW; text excludes adjacent concession bunkhouse and bunkhouse identity between the two is ambiguous, so bunkhouse not modeled rather than forced",
      "eb9123bb Barn (106m, 192m2, 33 Barn Rd) rejected: second barn NE, farther, not the HS-486 barn south of road at NRHP point"],
 gaps=['Bunkhouse contributing building not modeled (defe2b84 vs 3cae4f45 ambiguity, concession bunkhouse excluded per text)','Catslide/shed roof junctions simplified to main gable + lean-tos','Colours from B/W photos + text']),
'01000203':dict(slug='glacier',gers='1a09afe4-9f8b-4eb2-b8b5-eca51a30a29d',status='finished',eave=2.55,total=4.35,
 scores=dict(massingRoof=4,openingsBays=3.5,features=4,materials=4,footprintFit=4),
 ev=dict(stories=1,materials='log reverse saddle notch, wood-strip chinking, stone piers',roof='log-framed gable, corrugated metal, extends to full-width front porch',style='NPS Rustic snowshoe cabin',features='2 shuttered windows, vertical plank door, stoop on log base, woodstove metal flue, brown finish',quotes=['single-level structure constructed of logs with a reverse saddle notching','roofline extends to create a large log-framed front porch running the width of the cabin']),
 rej=["Only building in 1km envelope: 1a09afe4 (56.1m, 44.4m2) Overture name 'Patrol Cabin' = Lee Creek Patrol Cabin alias in nomination; place 'Lee Creek Snowshoe Cabin' 80m E; NRHP point is locator offset SE, no competing candidate"],
 gaps=['Porch side partial enclosures simplified','Log notch detail suggested by courses, not modeled per-log']),
'02000047':dict(slug='stillwater',gers='4304bf9d-35b0-4236-a3da-75b8f5a80bdd',status='finished',eave=6.0,total=8.7,
 scores=dict(massingRoof=4,openingsBays=3.5,features=3.5,materials=3.5,footprintFit=3.5),
 ev=dict(stories=2,materials='fieldstone foundation, metal siding over clapboard, brick chimney',roof='hipped asphalt, open hip wrap porch E+N',style='American Four-Square vernacular',features='centered entry flanked tall 1/1, 2 upper facade 1/1 shutters, turned porch posts, 2 small gable additions N',quotes=['vernacular American Four-Square building that stands two stories high','open, hip-roofed, wrap-around porch dominates the east facade']),
 rej=["Nearest 4304bf9d (35.2m, 199.3m2) accepted assumptive: only house-scale footprint within 81m in rural Stillwater Valley, square-ish plan = Four-Square+porch+additions merged; 3951 Highway 78 address point 192m NW is address/point offset, no competing house",
      "7a4e6801 (81m, 308m2, contains 2 Barham Road) rejected: addressed Barham Rd property SE, oversize"],
 gaps=['Footprint merges house+porch+additions; porch wrap simplified to E front','Chicken coop/garage outbuildings not modeled','Colours from B/W photos']),
'86002765':dict(slug='sanders',gers='81979e2a-8a9d-488d-b62b-bec588fa9668',status='finished',eave=7.0,total=7.35,
 scores=dict(massingRoof=3.5,openingsBays=3.5,features=3.5,materials=3.5,footprintFit=3.5),
 ev=dict(stories=2,materials='American-bond brick, tan pressed brick/tile N facade, concrete foundation',roof='flat built-up composition, protruding brick roof band',style='1911 hotel/saloon block',features='recessed entry, 3 upper front double-hung, HOTEL sign, 5 upper E windows, glass-block lower E, kitchen+cinder additions S/E/W, S slant porch; main 27x62ft',quotes=['rectangular, two story, American bond laid, brick building has a flat roof','main building stood 27 x 62 ft., with a one-story kitchen added on its south and east end']),
 rej=["Nearest 81979e2a (30.5m, 217.8m2, 16.1x26.8m) accepted assumptive: 801 Main Street West at its N edge = 101 Main renumbered; footprint = 27x62ft main + kitchen/cinder additions merged (width/depth exceed main block alone, labeled)",
      "c24b2b82 W rejected: Gem Saloon 808 Main, already claimed in Sanders index, contains 807 Main Street West",
      "e0e9ba09 E rejected: 508m2 merged block named Genki Asian Cafe, 709 Main Street West"],
 gaps=['Main/addition split inferred; footprint wider than 27ft main block','HOTEL sign blank slab, no lettering','Colours from B/W photo + text']),
'86002777':dict(slug='sanders',gers='fdd49909-8857-4d4a-9ccd-30358b692566',status='finished',eave=3.15,total=5.7,
 scores=dict(massingRoof=3.5,openingsBays=3,features=3.5,materials=3,footprintFit=3),
 ev=dict(stories=1.5,materials='single siding on sheathing, concrete foundation, brick stack N',roof='asbestos shingle hipped, flared eaves, W+S dormers 3-pane fixed',style='Craftsman-era house',features='front S porch under roof, lattice pier base, S window box to roofline colored-glass double-hung, 17-pane fixed by entry, W/E window-seat boxes',quotes=['asbestos shingle covered hipped roof, flaired eaves, a front porch protected by the roof','west and south side roof dormers containing 3-paned fixed windows']),
 rej=["Nearest 1fcdc66b (30.2m, 78m2) rejected: 906 Preston Avenue West address at its edge, sequence position is 906 not 916",
      "Reassigned fdd49909 (31.5m, 98.8m2): next house NW in Preston sequence 904 eef9277d (contains 904) -> 906 1fcdc66b -> fdd49909 unaddressed -> 112 Park 62d01dec claimed -> 1012 Preston 86002776 NW; hip-house scale fits 1.5-story form. Assumptive: no 916 address point in latest Overture",
      "eef9277d rejected contains 904 Preston; 62d01dec rejected already claimed House at 112 Park Street"],
 gaps=['Assumptive sequence reassignment, no 916 address point; field/OSM verification needed','Garage NW of house not modeled','Colours from B/W photo']),
'80002400':dict(slug='cascade',gers='f7588331-79f6-44a5-9206-ce11a93c94d4',status='finished',eave=3.65,total=4.0,
 scores=dict(massingRoof=4,openingsBays=4,features=3.5,materials=4,footprintFit=3.5),
 ev=dict(stories=1,materials='buff sandstone random ashlar, larger stones front, dressed sills/lintels',roof='solid 2x8 slightly pitched shed, built-up covering',style='stone jail 28x30ft',features='front W 2 tall barred windows flanking central door, no side openings, rear 3 high horizontal barred windows',quotes=['one-story jail was built of native stone','measures 28 by 30 feet (28-4 x 30-4 in nomination)','no openings on the sides of the building']),
 rej=["Nearest cb2f05c5 (30.5m, 209.5m2, 21x20m, contains 33 Castner Street) rejected: 2.6x jail area, oversize/other building, cannot root 28x30ft stone jail in it",
      "Reassigned f7588331 (39.4m, 87.5m2, rotated square): size/shape fits 80m2 jail; 37 Castner Street adjacent NE. Assumptive: no jail name/address point on footprint",
      "909f873b (46m, 113m2, S) rejected: 23 Castner Street house-scale S"],
 gaps=['Assumptive size-based reassignment; verify stone jail identity in field/OSM','Shed roof pitch approximated flat+parapet','Barred windows suggested dark, no bar geometry']),
'87001270':dict(slug='big_horn',gers='7c626859-6c67-4205-8202-447f54059ce2',status='held',eave=5.7,total=8.15,
 scores=dict(massingRoof=3,openingsBays=3,features=3,materials=3.5,footprintFit=2),
 ev=dict(stories=2,materials='shiplap siding, masonite rear addition',roof='jerkinhead asphalt, return cornices open eaves',style='two-story wooden dwelling',features='S central window each floor, E 1-story screened sunroom door S, N 1-story gable addition',quotes=['two story wooden rectangular dwelling','Jerkin head roof, with return cornices and open eaves']),
 rej=["Nearest 7c626859 (39.6m, 87.3m2, thin 4.2x20.6m N-S) between 123 and 117 3rd Avenue points (25 Third renumbered): identity plausible as merged main+sunroom+rear addition, BUT footprint width 4.2m vs photo house width ~7-8m; judge footprint-fit 2/5 <2.5, demoted held pending footprint split/rematch, model sculpted but not publishable"],
 gaps=['HELD footprint-fit 2/5: thin ML polygon cannot contain photo house width','Sunroom/rear addition zones inferred inside merged polygon'],
 held='Footprint 4.2x20.6m thin merged polygon vs two-story jerkinhead house ~7-8m wide in nomination photos; identity plausible (123/117 3rd Ave sequence) but footprint-fit 2/5, sculpted model held from manifest pending footprint split/rematch in latest Overture.'),
'82003168':dict(slug='gallatin',gers='aa38e71b-6e3d-48a6-99b8-30d86a03e3bd',status='finished',eave=3.05,total=5.95,
 scores=dict(massingRoof=4,openingsBays=3.5,features=3.5,materials=4,footprintFit=3.5),
 ev=dict(stories=1,materials='squared overlapped logs, vertical board joint cover',roof='steep gable',style='one-room log schoolhouse 1913',features='front gable door flanked square windows, 2 square windows E wall, ridge chimney, privy 50ft S not modeled',quotes=['one story log building with a gable roof, built in 1913','two square windows on the east wall']),
 rej=["Nearest ebe28443 (44.6m, 175.3m2) rejected: contains 15815 Portnell Road, house-scale diamond, too large for one-room school",
      "Reassigned aa38e71b (77.1m, 99m2, 9.2x11.5m rectangle W of house): school-scale gable rectangle. Assumptive: no name/address on footprint, NRHP point offset SE"],
 gaps=['Assumptive reassignment W of addressed house; verify in field/OSM','Privy S not modeled (no footprint)','Colours from B/W photo + log text']),
'71000483':dict(slug='wibaux',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1.5,materials='wood frame, asphalt shingle roof, 2 ridge chimneys',roof='gable with verandah, faces west after 1903 move',style='Victorian era house 25x75ft',features='25x75ft rectangular plan (7.6x22.9m, 174m2), verandah, moved/swung 1903 to face west',quotes=['wood frame one and one-half story structure approximately 25 x 75 feet in rectangular plan','now faces west']),
 rej=["Nearest e662dbc6 (55.4m, 100.6m2, thin 6.5x22m) rejected as defensible root: length fits 75ft but width/area ~58% of 25x75ft house, likely ML longitudinal split or outbuilding; da3e2152 (68.8m, 110m2) NW also partial",
      "6cb7cb47 (75.1m, 1836.6m2, named Pierre Wibaux County Museum, contains 112 Orgain Avenue East) rejected as footprint: site-scale merged museum polygon, cannot root house form without fabrication",
      "Place 'Pierre Wibaux House' point 37.5m E of NRHP point sits in area with no building footprint in latest Overture; held unmatched census entry, no model file, not forced onto thin split or museum polygon"],
 gaps=['Held unmatched; needs footprint split/redraw or field/OSM verification of house vs museum grounds'],
 held='No defensible footprint in latest Overture 2026-12-16.0: nearest e662dbc6 thin 6.5x22m/101m2 vs 25x75ft/174m2 house (likely split/outbuilding), museum polygon 6cb7cb47 is 1837m2 site-scale merged, Pierre Wibaux House place point has no footprint. Held unmatched census entry, no model file.'),
'91000758':dict(slug='ravalli',gers=None,status='held',eave=None,total=None,
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1.5,materials='wood frame clapboard contrasting widths, ashlar cast concrete block foundation, asphalt shingle',roof='broad gable length of house, projecting eaves exposed rafters, S gabled dormer',style='simplified Craftsman bungalow',features='W facade projecting gable entry porch off-center, cottage fixed window diamond leaded, E full-width enclosed sunporch ca1930, garage SE corner',quotes=['1.5-story wood-framed residence, rectangular, oriented toward Pine Street to the west','west facade dominated by a projecting entry porch']),
 rej=["Nearest b526395c (28.5m, 52.7m2 small) and 461194f4 (28.6m, 212.5m2 S) rejected: no Pine Street address convergence; near addresses are 801 East 2nd Street (66b7cdd4 contains it, 38.5m, 155m2) and 232 Railroad Avenue (532a8a3e warehouse), none matches 214 Pine St / Block 25 Lots 1-2",
      "NRHP point sits in empty area between E 2nd/Railroad candidates; forcing 66b7cdd4 (801 E 2nd) would fabricate renumbering without evidence. Held unmatched census entry, no model file"],
 gaps=['Held unmatched; needs Pine St parcel/address verification or OSM/field check before GERS assignment'],
 held='No defensible footprint in latest Overture 2026-12-16.0: candidates addressed 801 East 2nd Street / 232 Railroad Avenue, none converges with 214 Pine St (Block 25 Lots 1-2), NRHP point in empty area. Held unmatched census entry, no model file.'),
}
county_names={'glacier':'Glacier','stillwater':'Stillwater','sanders':'Sanders','cascade':'Cascade','big_horn':'Big Horn','gallatin':'Gallatin','wibaux':'Wibaux','ravalli':'Ravalli'}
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
                     'overtureRelease':phase['release'],'bounds':rec['envelope1km'],'expansionM':1000},
            'evidence':{**info['ev'],'materialsLinks':[q['nominationTextUrl'],q['nominationPhotosUrl'],q['nrhpUrl']],
                        'cache':[f'conflation/montana-tierc-batchc/cache/{ref}-Text.pdf',f'conflation/montana-tierc-batchc/cache/{ref}-Photos.pdf'],
                        'label':None,'readViewed':'Section 7/inventory text read (pdftotext) + photo pages viewed (pdftoppm) 2026-12-28'},
            'model':{'status':info['status'],'file':model_path,'bytes':len(data) if data else None,'sha256':sha,
                     'iterations':3 if gers else 0,'eaveHeightM':info['eave'],'totalHeightM':info['total'],
                     'script':f'pipeline/manual/{ref}.py' if gers else None,'review':f'pipeline/manual-review/{ref}-REVIEW.md',
                     'reviewer':'same-agent critical judge second/third pass (depth 2/2, cannot spawn separate reviewer; NOT independent review)',
                     'scores':info['scores'],'gaps':info['gaps']},
            'provenance':{'method':'Tier C batch C 2026-12-28: per-target NRHP point +1km envelopes, latest Overture via STAC range-read (buildings/addresses/places), candidate rejection/reassignment; MANUAL bespoke from nomination text read + photos viewed, rooted in latest Overture footprint, render-vs-photo iteration x3 incl same-agent critical judge; no generic generator, no photo textures' if gers else 'Tier C batch C 2026-12-28: per-target +1km envelope, latest Overture via STAC, candidate rejection; held unmatched, no sculpt (footprint not defensible)',
                          'phase1':'conflation/montana-tierc-batchc/phase1.json','overtureRelease':phase['release'],
                          'renders':[f'pipeline/manual-review/{ref}-render{i}.png' for i in (1,2,3)] if gers else []}}}
        idx['models'][key]=entry
        print('added',slug,ref,info['status'],len(data) if data else None)
        # REVIEW.md
        scores=info['scores']; mean=round(sum(scores.values())/len(scores),2)
        iter_lines=(['render1 initial sculpt from text/photos, rooted in chosen footprint',
                     'render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)',
                     'render3 JUDGE same-agent: re-render vs photo viewpoint, scores below'] if gers else
                    ['No sculpt: footprint not defensible in latest Overture, forcing candidate would fabricate siting/form'])
        lines=[f"# {ref} {q['name']} — REVIEW (Tier C batch C 2026-12-28)","",
          f"Match: {entry['metadata']['match']['status']} GERS {gers} assumptive=True tier {q.get('tier')} distanceM {entry['metadata']['match']['distanceM']}",
          "Evidence: "+"; ".join(info['rej']),"",
          f"Nomination: {q['nominationTextUrl']} | {q['nominationPhotosUrl']} (cache conflation/montana-tierc-batchc/cache/{ref}-*.pdf, text read, photos viewed)","",
          "## Iterations"]+[f"- {x}" for x in iter_lines]+["",
          "## Critical judge (same-agent second/third pass, depth limit — NOT independent review)",
          f"Scores /5: {scores} mean {mean}. Footprint-fit >=2.5 required to publish.",
          "","## Gaps"]+[f"- {x}" for x in info['gaps']]+["",
          f"Result: {info['status']}"+(f" {model_path} bytes={len(data)} sha256={sha}" if data and not held else f" — {info.get('held')}")]
        (ROOT/f'pipeline/manual-review/{ref}-REVIEW.md').write_text("\n".join(lines)+"\n")
    idx['overtureLatest']=phase['release']
    idx['pipelineChurnTierCBatchC']={'date':'2026-12-28','refs':refs,'expansionM':1000,'crs':'WGS84; metric EPSG:32612','phase1':'conflation/montana-tierc-batchc/phase1.json'}
    models=idx['models']
    idx['counts']={'entries':len(models),'finished':sum(e['status']=='finished' for e in models.values()),
     'held':sum(e['status']=='held' for e in models.values()),'queued':sum(e['status']=='queued' for e in models.values()),
     'publishableRefs':sum(len(e.get('web') or []) or (len(e['nrhpRefs']) if e['publishable'] else 0) for e in models.values())}
    with open(idx_path,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
    print(slug,idx['counts'])
