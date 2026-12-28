import json, yaml, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
phase={"records":{},"release":"2026-12-16.0"}
for fn in ("phase1.json","phase1b.json","phase1c.json"):
    p=json.load(open(ROOT/f'conflation/tierc-t4/{fn}'))
    for r,rec in p['records'].items():
        if r in phase['records']:
            phase['records'][r]['candidates']=rec['candidates']+phase['records'][r]['candidates']
        else: phase['records'][r]=rec
def S(m,o,f,ma,fp): return dict(massingRoof=m,openingsBays=o,features=f,materials=ma,footprintFit=fp)
INFO={
'86000886':dict(slug='carbon',gers=None,status='held',eave=None,total=None,scores=S(0,0,0,0,1.5),
 ev=dict(stories=2,materials='lapped siding sandstone foundation',roof='hipped center flat asbestos shingles',style='vernacular hipped cottage/four-square',features='asym facade ornate door transom paired 1/1, rear shed addition, isolated E entrance',quotes=['vernacular hipped cottage, a classic box with almost square floor plan','stands alone and serves as a focal point at the east entrance into Joliet']),
 rej=["Nearest cfc18b96 (81.0m,129m2,526 E Front) and 476e9d4d (81.5m,105m2,528 E Front) essentially tied adjacent houses S of point; no address/name convergence for Front St Smith house, forcing either fabricates identity. Held census, no model."],
 gaps=['Held unmatched; needs parcel/address verification which Front Ave house is Smith'],held='No defensible footprint: 526 vs 528 East Front Avenue candidates tied at 81m, no convergence. Held census, no model file.'),
'11000114':dict(slug='carbon',gers=None,status='held',eave=None,total=None,scores=S(0,0,0,0,1),
 ev=dict(stories='tall chapel+lower wings',materials='reinforced concrete stucco',roof='low gable chapel, shed crypt wings, concrete/copper orig',style='Prairie School communal mausoleum 232 crypt',features='modified cruciform E facing, temple front PAX, bronze doors, 3 stained clerestory, parapets; photos not digitized text-only',quotes=['modified cruciform plan, facing due east','measures 45 feet north-south by 85 feet']),
 rej=["No 45x85ft/355m2 cruciform footprint near point: nearest 155907a8 19m2 shed 87m, 49ce94e1 117m2 96m SW, 21ebe6e4/0e1eb1f3 Pepsi Dr storage 130-146m rejected. Held census text-only, no model."],
 gaps=['Held unmatched; mausoleum footprint absent/merged in latest Overture','Photos not digitized'],held='No defensible footprint for 45x85ft cruciform mausoleum in latest Overture; nearest are shed/storage. Held census, no model file.'),
'87001234':dict(slug='carbon',gers=None,status='held',eave=None,total=None,scores=S(0,0,0,0,1),
 ev=dict(stories=2,materials='unpainted clapboard wood frame',roof='wood shingle gabled projections S, 3 brick chimneys',style='largest residence Bridger 1909',features='long rectangular, 2 S gable projections, square bay, E side entry, porch/balcony removed',quotes=['largest residence in Bridger','two story wood frame dwelling','long and rectangular in shape']),
 rej=["Only candidate within 300m b92a840c 188m 53m2 8x7.5m, far too small for largest 2st long residence; house footprint absent (possibly demolished). Held census, no model."],
 gaps=['Held unmatched; verify extant/footprint redraw'],held='Only footprint 53m2 at 188m contradicts largest-residence nomination. Held census, no model file.'),
'86000891':dict(slug='carbon',gers='7866c7ba-23a3-4950-8ed5-3b61450d99da',status='finished',eave=7.0,total=7.35,scores=S(3.5,3.5,3.5,3.5,3),
 ev=dict(stories=2,materials='common-bond brick sandstone ashlar foundation',roof='flat decorated brick cornice',style='vernacular commercial brick hotel 1906',features='sym facade centered door porch, 2nd door porch roof, side row 10 segmental 1/1, 19SMITH06 panel, garage addition',quotes=['two story common bond brick building','long axis parallels Central Avenue','row of 10 windows']),
 rej=["7866c7ba (18m,343m2,202 S Main) accepted assumptive SE Main/Central long block hotel+garage merged","fbcc165d rejected claimed Fire Hall 86000884/Town Hall","3eede15b/dfc6c75a N-side Central rejected"],
 gaps=['Footprint merges hotel+garage/additions','Sign panel blank no lettering','Colours B/W']),
'91000381':dict(slug='big_horn',gers='11816589-ff5f-4d38-9538-005ec86dde66',status='finished',eave=3.1,total=5.9,scores=S(3.5,3.5,3.5,3.5,3),
 ev=dict(stories=1,materials='weatherboard concrete foundation',roof='gable asphalt, hipped front porch',style='Craftsman bungalow 1911',features='full-width enclosed porch square columns, polygonal S bay, rafter tails, brick chimney SW, rear addition',quotes=['one story, wood frame Bungalow','front porch with a hipped roof extends nearly the full width']),
 rej=["Queue/nomination UTM point ~10km W of Hardin (10 buildings/1km, no Cody); supplemental +1km at Overture 502 North Cody Avenue address point: 11816589 4m from address accepted","bf2ed50f rejected contains 512 Cody, bc1be111 contains 514"],
 gaps=['Thin long footprint merges house+porch+rear addition','Colours B/W']),
'81000659':dict(slug='big_horn',gers='c913ae55-41b3-4f6d-8ce9-6931e79cf087',status='finished',eave=5.4,total=7.9,scores=S(3.5,3,3,3.5,3),
 ev=dict(stories='1+1.75 T',materials='log V-bevel siding + frame',roof='gable porches along lengths',style='homestead T house',features='1897 16x28 log +1920 21x30 frame, covered porches; chicken house/shop/garage not modeled',quotes=['21x30 1 3/4 story frame section','forming a T shaped house']),
 rej=["c913ae55 OSM nearest cluster 167m SW 145m2 accepted assumptive main house","35f941a9/92216685 ML duplicates/outbuildings in same cluster rejected for main entry"],
 gaps=['Complex: outbuildings not modeled','Cluster identity assumptive, verify field/OSM']),
'87001281':dict(slug='big_horn',gers=None,status='held',eave=None,total=None,scores=S(0,0,0,0,1.5),
 ev=dict(stories=1.5,materials='clapboard wood frame',roof='jerkinhead asphalt S shed dormer 3/1',style='pattern-book house c1921',features='E enclosed sunporch hip 8 3/1, rear hip addition, garage Hester',quotes=['one and a half story rectangular wood frame dwelling','clipped gable or jerkin head']),
 rej=["Nearest 94741101 claimed Simmonsen 87001273 (6 S George), 7e84ab0e claimed Stevens 87001280; next 0d3604bf thin 20.7x6m contains 10 S George and 21d13efd contains 14 S George, neither converges with Trytten George St lot. Held census, no model."],
 gaps=['Held; needs lot/address sequence verification'],held='Nearest claimed by Simmonsen/Stevens; remaining George St candidates addressed 10/14, thin or non-convergent. Held census, no model file.'),
'87001266':dict(slug='madison',gers=None,status='held',eave=None,total=None,scores=S(0,0,0,0,1),
 ev=dict(stories=1,materials='coursed rubble stone',roof='gable corrugated metal',style='powder house',features='square, S riveted steel door, no windows, vent holes',quotes=['one story square building with a gable roof','no windows']),
 rej=["No candidate within 300m in +1km envelope (40 buildings fetched, all farther Pony); small stone square footprint absent. Held census, no model."],
 gaps=['Held unmatched; footprint redraw/field verify'],held='No footprint within 300m in latest Overture. Held census, no model file.'),
'85003380':dict(slug='madison',gers='bd77306d-739c-464c-bf4b-028486eeabd5',status='finished',eave=5.4,total=14.8,scores=S(4,3.5,4,4,4),
 ev=dict(stories='nave+3st tower',materials='sandstone granite foundation',roof='fish-scale metal gable 4 dormers/side',style='Gothic Revival Link & Haire',features='cruciform, shouldered bell tower octagonal roof, stained Gothic arches, oak doors',quotes=['modified cruciform ecclesiastical Gothic plan','three story, single bell tower with an octagonal roof']),
 rej=["Queue point ~1km E of Laurin; supplemental +1km at published church coords: bd77306d NAMED Saint Mary of the Assumption Catholic Church accepted","d797dc84/d51f996f ML splits of same church rejected"],
 gaps=['Tower octagon suggested square+spire','Dormers simplified']),
'01000921':dict(slug='stillwater',gers='3c17fb29-52c3-484c-b25c-cca07736ceea',status='finished',eave=3.2,total=5.6,scores=S(4,3.5,3.5,4,3.5),
 ev=dict(stories=1,materials='hewn log half-dovetail mortar',roof='steep hipped asphalt',style='vernacular log homestead',features='L 33x40ft, S entry porch, paired 2/2, 2 brick chimneys; ag buildings/root cellar not modeled',quotes=['one-story house of horizontal logs','steep hipped roof','33 feet north/south by 40 feet east/west']),
 rej=["3c17fb29 contains 467 West Rosebud Road 90m accepted assumptive log house","fb3284ec/c0ce3df8 N/E agricultural buildings rejected"],
 gaps=['Complex ag buildings not modeled','Log courses suggested']),
'86002949':dict(slug='stillwater',gers='483bca08-7baa-41f4-994f-41ce8e4ff1ed',status='finished',eave=6.0,total=7.6,scores=S(3.5,3.5,3.5,3.5,3),
 ev=dict(stories='1 on elevated base',materials='cobblestone concrete band brick diamonds',roof='low gable 1975 orig flat',style='Cobblestone Grade School 1921',features='70x79ft, central pavilion HIGH SCHOOL, 5+5 windows/side, end pavilions; Sandstone School not modeled (reported demolished 2025)',quotes=['rectangular-shaped, 70 x 79 building','one story on an elevated base']),
 rej=["Queue point ~700m S; supplemental +1km at Overture Cobblestone place 142 S Woodard: 483bca08 contains place accepted, footprint merges complex","a54b5f2c adjacent E rejected as separate/Sandstone-side polygon","7d8df9ea rejected Absarokee Elementary"],
 gaps=['Merged complex footprint wider than Cobblestone alone','Sandstone School not modeled','HIGH SCHOOL slab no lettering']),
'80002419':dict(slug='golden_valley',gers=None,status='held',eave=None,total=None,scores=S(0,0,0,0,1.5),
 ev=dict(stories='complex',materials='log stone frame',roof='tin/metal various',style='ranch complex 6 structures',features='log cabin, log house, ranch house, log barn, stone barn, frame barn',quotes=['consists of six frame structures','various structures serving together as a single unit']),
 rej=["Prev screened complex-held, still: 6-structure complex no single defensible main GERS; nearest 21efad8d 175m2 at 31 Hwy300 in Ryegate does not converge with E-of-Ryegate ranch. Held census, no model."],
 gaps=['Complex-held; needs per-structure packets'],held='Six-structure ranch complex, no single defensible main footprint (prev screened, reconfirmed). Held census, no model file.'),
'82003171':dict(slug='golden_valley',gers='12fca804-d5b0-4c81-afd9-9a74ec97979c',status='finished',eave=4.3,total=10.4,scores=S(4,3.5,4,4,3.5),
 ev=dict(stories=1,materials='white clapboard wood',roof='shingle gable steeple',style='vernacular church 1917',features='bell tower SW, double doors steps, pointed-arch stained/frosted windows',quotes=['built in 1917 of wood with a shingled roof and clapboard siding','pointed arch fenestration']),
 rej=["12fca804 NAMED Grace Lutheran Church 17 S Barber reassigned 255m accepted","f30c8c88/00ba997b nearer Barber houses rejected"],
 gaps=['Steeple simplified','Colours white per text']),
'83001076':dict(slug='silver_bow',gers='a9ad5457-a903-4354-b2a1-859ba053f3ad',status='finished',eave=6.3,total=8.4,scores=S(4,4,3.5,4,4),
 ev=dict(stories=2,materials='coursed rubble stone cut quoins',roof='hip rolled asphalt',style='brewery malt house',features='20x60ft N-S, 5 S/6 E windows brick arches, 2 E doors, S basement door, chimneys N/SE; washroom not modeled',quotes=['two story, coursed rubble stone','about 20 x 60, the long sides run due north and south']),
 rej=["a9ad5457 61m 8.1x19.7m size/orientation fit accepted assumptive","31320bc1 E-W 20.7x9.6 rejected orientation/other"],
 gaps=['Washroom NW not modeled']),
'08001287':dict(slug='silver_bow',gers='3e3cd3b9-410f-4191-b12f-564c41d8ea39',status='finished',eave=5.9,total=8.8,scores=S(3.5,3,3.5,3.5,3),
 ev=dict(stories=2,materials='log lower board-batten upper',roof='corrugated metal front gable + shed E',style='Mountain Horse Barn',features='N double barn+hayloft doors diamond window, E 4 loft windows, S paired doors; photos not digitized text-only',quotes=['original rectangular, two-story front-gabled component','log first story beneath a wood-frame second story']),
 rej=["Queue lon -106.687 erroneous for Melrose; supplemental +1km at -112.687,45.6304: 3e3cd3b9 S of Melrose School W side Hecla accepted assumptive","92e0a474 rejected Melrose School, 4b9a4a8d/8ca075be E-side houses rejected"],
 gaps=['Text-only, photos not digitized','Assumptive identity S of school, verify field/OSM']),
}
county_names={'carbon':'Carbon','big_horn':'Big Horn','madison':'Madison','stillwater':'Stillwater','golden_valley':'Golden Valley','silver_bow':'Silver Bow'}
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
                        'cache':[f'conflation/tierc-t4/cache/{ref}-Text.pdf',f'conflation/tierc-t4/cache/{ref}-Photos.pdf'],
                        'label':'text-only, photos not digitized' if ref in ('11000114','08001287') else None,
                        'readViewed':'Nomination text read (pdftotext) + photo pages viewed (pdftoppm contact sheets) 2026-12-28; Mausoleum/Wold photos not digitized, text-only'},
            'model':{'status':info['status'],'file':model_path,'bytes':len(data) if data else None,'sha256':sha,
                     'iterations':3 if gers else 0,'eaveHeightM':info['eave'],'totalHeightM':info['total'],
                     'script':f'pipeline/manual/{ref}.py' if gers else None,'review':f'pipeline/manual-review/{ref}-REVIEW.md',
                     'reviewer':'same-agent critical judge second/third pass (depth 2/2, cannot spawn separate reviewer; NOT independent review)',
                     'scores':info['scores'],'gaps':info['gaps']},
            'provenance':{'method':'Tier C tranche4 S/Central 2026-12-28: per-target NRHP point +1km envelopes, latest Overture via STAC range-read (buildings/addresses/places), candidate rejection/reassignment incl supplemental corrected-center +1km envelopes (phase1b/c) where queue point demonstrably erroneous; MANUAL bespoke from nomination text read + photos viewed, rooted in latest Overture footprint, render-vs-photo iteration x3 incl same-agent critical judge; no generic generator, no photo textures' if gers else 'Tier C tranche4 S/Central 2026-12-28: per-target +1km envelope, latest Overture via STAC, candidate rejection; held census, no sculpt (footprint/complex not defensible)',
                          'phase1':'conflation/tierc-t4/phase1.json (+phase1b/c corrected centers)','overtureRelease':phase['release'],
                          'renders':[f'pipeline/manual-review/{ref}-render{i}.png' for i in (1,2,3)] if gers else []}}}
        idx['models'][key]=entry
        print('added',slug,ref,info['status'],len(data) if data else None)
        scores=info['scores']; mean=round(sum(scores.values())/len(scores),2)
        iter_lines=(['render1 initial sculpt from text/photos, rooted in chosen footprint',
                     'render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments where applied: ridge/pavilion/tower/doors/azimuth)',
                     'render3 JUDGE same-agent: re-render vs photo viewpoint, scores below'] if gers else
                    ['No sculpt: footprint/complex not defensible in latest Overture, forcing candidate would fabricate siting/form'])
        lines=[f"# {ref} {q['name']} — REVIEW (Tier C tranche4 S/Central 2026-12-28)","",
          f"Match: {entry['metadata']['match']['status']} GERS {gers} assumptive=True tier {q.get('tier')} distanceM {entry['metadata']['match']['distanceM']}",
          "Evidence: "+"; ".join(info['rej']),"",
          f"Nomination: {q['nominationTextUrl']} | {q['nominationPhotosUrl']} (cache conflation/tierc-t4/cache/{ref}-*.pdf, text read, photos viewed; Mausoleum/Wold text-only)","",
          "## Iterations"]+[f"- {x}" for x in iter_lines]+["",
          "## Critical judge (same-agent second/third pass, depth limit — NOT independent review)",
          f"Scores /5: {scores} mean {mean}. Footprint-fit >=2.5 required to publish.",
          "","## Gaps"]+[f"- {x}" for x in info['gaps']]+["",
          f"Result: {info['status']}"+(f" {model_path} bytes={len(data)} sha256={sha}" if data and not held else f" — {info.get('held')}")]
        (ROOT/f'pipeline/manual-review/{ref}-REVIEW.md').write_text("\n".join(lines)+"\n")
    idx['overtureLatest']=phase['release']
    idx['pipelineChurnTierCT4']={'date':'2026-12-28','refs':refs,'expansionM':1000,'crs':'WGS84; metric EPSG:32612','phase1':'conflation/tierc-t4/phase1.json'}
    models=idx['models']
    idx['counts']={'entries':len(models),'finished':sum(e['status']=='finished' for e in models.values()),
     'held':sum(e['status']=='held' for e in models.values()),'queued':sum(e['status']=='queued' for e in models.values()),
     'publishableRefs':sum(len(e.get('web') or []) or (len(e['nrhpRefs']) if e['publishable'] else 0) for e in models.values())}
    with open(idx_path,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
    print(slug,idx['counts'])
