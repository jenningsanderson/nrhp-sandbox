import json, yaml
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
phase=json.load(open(ROOT/'conflation/carbon-churn/phase1.json'))
idx_path=ROOT/'models/montana/carbon/index.yaml'
idx=yaml.safe_load(open(idx_path))
order=['87001246','89000155','92001780']
chosen={'89000155':'fb772406-3f83-4c9f-b860-cfb83b9840f8',
'92001780':'8c87cf36-1754-475a-b867-fa03db2f33bc'}
rejection={
'87001246':["Nearest 51235bc2 (17.36m, 320.9m2) rejected: named Bridger Town Hall/Police in latest Overture, contains 314 East Broadway Avenue + 108 South D Street, places Bridger Police Department inside / Town of Bridger + City Court adjacent - municipal reuse/other building, not a 2400 sq ft (223m2) board-and-batten wool warehouse with two-story elevator",
 "fabef500 (27.63m, 165.9m2, contains 404 East Broadway) and c0e3a982 (35.78m, 132.9m2, contains 403 East Broadway) rejected: addressed Broadway buildings, too small, no elevator height (ML h~4.0/3.8 vs photo two-story elevated portion + headhouse)",
 "cf0ce096 (49.84m, 616.5m2 merged elevator-complex-scale, contains 311 East Broadway) rejected as a footprint: oversize merged polygon, cannot root warehouse form in it without fabrication",
 "Carbon County Preservation Plan (updated 2022) lists 'Wool Warehouse, Bridger (87001246) *demolished' (search result 2026-12-28, static1.squarespace.com 2022 Preservation Plan Final.pdf); consistent with no tall elevator footprint among latest-Overture candidates (all h 3.1-4.3m). Held unmatched census entry, no model file, not forced onto Town Hall"],
'89000155':["Nearest f1e78fff (8.57m, 39.4m2, 7.5x8.9m) rejected as main house: cabin-scale; nomination guest cabin 20x12ft SW of main house / cabins SW - this is an outbuilding, not the 12-room main ranch house",
 "Reassigned fb772406 (15.12m, 168.3m2, 25.0x12.8m irregular): contains exact address 246 Deadman Creek Road; large irregular plan matches 'central block with ells on either end', 12 rooms, single-story log main house (contributing=14 complex; main house only modeled)"],
'92001780':["Nearest 8c87cf36 (9.58m, 153.0m2, 18.3x9.6m E-W rectangle) accepted assumptive: contains 12 Montana Avenue North (listed 10 N. Montana - adjacent/renumbered address point inside footprint), east end toward N Montana Ave which house faces east onto; long E-W plan = enclosed east porch + main block + west rear additions merged",
 "2b133bd1 (11.23m, 85.3m2, SE) rejected: south of house lot, site of moved doctor's office / other building, no Montana Ave address inside",
 "c2e946f3 (12.56m, 51.2m2, W) identified as contributing barn/garage at west end of lot by alley (text) - separate footprint, not modeled, not the house",
 "a3f2ddab / 2d119131 rejected: already claimed in index (92001783 / 92001781 Fromberg Methodist-Episcopal Church, contains 14 Montana Avenue North + church place inside)"]}
evidence={
'87001246':{'stories':'1 + two-story elevated portion/headhouse','materials':'wood frame, board-and-batten main, plank elevated, concrete foundation','roof':'gable storage + elevated section, rolled cover','style':'Northern Pacific wool warehouse 1900, bean-cleaning elevator added 1920s','features':'2400 sq ft, loading dock 3 sides, two cargo doors with five-light transoms on W (rail) and E (street) elevations, windows plank-covered, adjacent abandoned NP rail bed','quotes':['large wood frame warehouse is composed of two sections: the two-story elevated portion and the large, gable roofed storage portion','Two cargo doors with five-light transoms above are found on both the west elevation facing the rail line as well as the east elevation facing the street']},
'89000155':{'stories':1,'materials':'log walls chinked red mud then mortar, stone foundation, limestone chimney','roof':'gable, wood shingle (NPS replaced 1984)','style':'vernacular log ranch house, central Wasson block pre-1926 + Lockhart additions 1926-38','features':'12 rooms, central block with ells either end (N ell right, S ell left), limestone fireplace/chimney west end living room c.1930, 4/4 double-sash windows; 14 contributing resources, main house only modeled','quotes':['structure contained 12 rooms, a central block with ells on either end','house is single story, gable roofed','chimney built of limestone quarried on the place was added to the west end of the living room']},
'92001780':{'stories':1.5,'materials':'wood frame, clapboard main, wood shingles gambrel ends, concrete foundation','roof':'front-facing (east) gambrel 1912, wood shingle, wide boxed eaves partial returns, open gambrel eaves purlin tails','style':'Colonial Revival','features':'three-quarter-length shed dormers both sides, full-length enclosed east porch low hip roof, two west rear additions (N hip 1912/15, S flat porch 1940), exterior brick chimneys N+W, 1/1 windows single+paired; barn west end lot contributing, not modeled','quotes':['house faces east onto North Montana Avenue','front-facing gambrel roof was added in 1912','three-quarter length dormer projects from both sides of the roof','barn stands behind the house at the west end of the lot']}}
for ref in order:
    rec=phase['records'][ref]; q=rec['queue']
    gers=chosen.get(ref); key=gers or f'unmatched-{ref}'
    if key in idx['models']: print('skip existing',key); continue
    cand=next((c for c in rec['candidates'] if c['gers']==gers),None)
    top5=[{k:c.get(k) for k in ('gers','distanceM','areaM2','widthM','depthM','height','name','names','sources','geometry','nearAddresses','nearPlaces','alreadyInIndex')} for c in rec['candidates'][:5]]
    held = gers is None
    entry={
      'gersId':gers,'nrhpRefs':[ref],'status':'held' if held else 'queued','publishable':False,
      'held':held,'heldReason':('Demolished (Carbon County Preservation Plan updated 2022 lists 87001246 *demolished) and no defensible footprint in latest Overture 2026-12-16.0: nearest 51235bc2 is Bridger Town Hall/Police (314 E Broadway/108 S D St), other candidates addressed Broadway buildings or merged elevator complex, none with elevator height/form. Held unmatched census entry, no model file.' if held else None),
      'heldRefs':[ref] if held else [],'staleHeldReason':None,'county':'Carbon','countySlug':'carbon','alsoInCounties':[],
      'modelFile':None,'modelPath':None,'bytes':None,'sha256':None,'web':[],
      'metadata':{
        'nrhp':{'ref':ref,'name':q['name'],'category':'building','address':q['address'],'city':q['city'],'county':'Carbon','state':'Montana','lon':q['lon'],'lat':q['lat'],'listed':q.get('certDate'),'description':q.get('description'),'contributingBuildings':q.get('contributingBuildings'),
                'nominationTextUrl':q['nominationTextUrl'],'nominationPhotosUrl':q['nominationPhotosUrl'],'nrhpUrl':q['nrhpUrl']},
        'match':{'status':'unmatched' if held else 'matched','gers':gers,'tier':q.get('tier'),'queueScore':q.get('score'),
                 'distanceM':cand['distanceM'] if cand else None,'areaM2':cand['areaM2'] if cand else None,
                 'assumptive':True,'evidence':rejection[ref],'candidates':top5,
                 'overtureRelease':phase['release'],'bounds':rec['envelope1km'],'expansionM':1000},
        'evidence':{**evidence[ref],'materialsLinks':[q['nominationTextUrl'],q['nominationPhotosUrl'],q['nrhpUrl']],
                    'cache':[f'conflation/carbon-churn/cache/{ref}-Text.pdf',f'conflation/carbon-churn/cache/{ref}-Photos.pdf'],
                    'label':None,'readViewed':'Section 7 text read (pdftotext) + photo pages viewed (pdftoppm) 2026-12-28'},
        'model':{'status':'held' if held else 'queued','file':None,'iterations':0,'reviewer':None},
        'provenance':{'method':'Phase1 Carbon churn 2026-12-28: per-target NRHP point +1km envelopes, latest Overture via STAC range-read (buildings/addresses/places), candidate rejection/reassignment by address-inside/size/name/demolished evidence','phase1':'conflation/carbon-churn/phase1.json'}
      }}
    idx['models'][key]=entry
    print('added',ref,key,entry['status'])
idx['overtureLatest']=phase['release']
idx['pipelineChurn']={'date':'2026-12-28','scope':'Carbon unmatched Tier A/B not in index (3, all Tier B)','expansionM':1000,'crs':'WGS84; metric EPSG:32612','phase1':'conflation/carbon-churn/phase1.json',
 'envelopes':{r:phase['records'][r]['envelope1km'] for r in order},
 'fetched':{r:{k:phase['records'][r][k] for k in ('buildingsFetched','addressesFetched','placesFetched')} for r in order}}
models=idx['models']
idx['counts']={'entries':len(models),'finished':sum(e['status']=='finished' for e in models.values()),
 'held':sum(e['status']=='held' for e in models.values()),'queued':sum(e['status']=='queued' for e in models.values()),
 'publishableRefs':sum(len(e.get('web') or []) or (len(e['nrhpRefs']) if e['publishable'] else 0) for e in models.values())}
with open(idx_path,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
print(idx['counts'])
