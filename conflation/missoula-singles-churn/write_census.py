import json, yaml, glob
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
phase=json.load(open(ROOT/'conflation/missoula-singles-churn/phase1.json'))
phase1b=json.load(open(ROOT/'conflation/missoula-singles-churn/phase1b.json'))
# ref: (county, slug, chosen gers or None, heldReason or None, rejection[], evidence{})
D={
'11000701':('Missoula','missoula','fb6fbb0b-276e-4a06-b509-dfbbcbe8df1d',None,
 ["Nearest fb6fbb0b (16.6m, 98.7m2, 20.7x4.7m rotated rectangle, ML h5.81) accepted assumptive: contains 19827 Old Highway 93 South; long axis ENE = 52x24ft church (15.8x7.3m, ML footprint narrower/shrunk, area 98.7 vs 116m2 nominal)",
  "2c7a9b5c (314.6m, 853.9m2, named Florence-Carlton Community Church, contains listed 20075 Old Highway 93) rejected: the 1980s NEW church south of historic church per Section 7, not the historic building",
  "Other candidates 89m+ are Sun Valley Rd houses, no church form/address"],
 {'stories':1,'materials':'wood frame, white clapboard/weatherboard, concrete foundation','roof':'steep front (east) gable, green asphalt shingles, boxed eaves','style':'Late Gothic Revival one-room church','features':'52x24ft, east vestibule with gable + double doors + stained-glass gothic arch, cupola with bell + cross at east ridge, 3 lancet windows each side, brick chimney west ridge, arborvitae corners','quotes':['one story, wood-frame building measuring 52 feet by 24 feet','small vestibule on the front (east) elevation','cupola on a square base','Each of the side elevations (north and south) contains three, two-light lancet windows'],'label':'Photos PDF not digitized (PNG placeholder); Text PDF photos pp.23-24 viewed as substitute'}),
'86000584':('Missoula','missoula','87224841-f1df-4258-b8c3-e6e78b87ca04',None,
 ["Nearest cabins 9230056f/a3e9c96c/01755b5f (5-22m, 38-73m2) rejected as main lodge: small sleeping cabins of the 20-building complex",
  "Reassigned 87224841 (111.2m, 340.2m2 irregular, 27.7x23.7m bbox, ML h5.39): contains exact 4200 Boy Scout Road + Camp Paxson Preservation Project place inside; only lodge-scale footprint in envelope, vs main lodge 76x60ft (23.2x18.3m, 424m2 nominal; ML under-traces log walls/west addition)",
  "Complex = 20 log structures; main lodge (building No.1) only modeled, other 19 contributing not modeled"],
 {'stories':1,'materials':'9-14in western larch logs, log-slab west addition','roof':'low gable, cedar shingle, wide eaves, exposed purlins','style':'CCC rustic log lodge 1939-40','features':'76x60ft main lodge kitchen/dining/recreation, stone chimney, covered entry porch SW, upright corner posts replacing saddle notches, west addition','quotes':['main lodge is constructed of 9- to 14-inch diameter western larch logs','measures 76 feet by 60 feet','addition was constructed on the west end of the lodge'],'label':None}),
'00001522':('Deer Lodge','deer_lodge','faeb387e-f940-4e50-98f4-bad408a09482',None,
 ["Nearest 82c27f38 Holy Family Catholic Church / ee9a5748 hospital (12-25m) rejected: named church/hospital on W Pennsylvania Ave, NRHP point offset ~170m north of building",
  "10501d9e/d879ef8a (336/156m2, contain 10 Main Street addresses) rejected: north side of W Commercial, front would face south, contrary to north front facade",
  "Reassigned faeb387e (420m2, 28.2x14.8m rotated rectangle, ML h4.91): south side of W Commercial fronting north, contains 115 W Commercial Ave (listed 125, adjacent renumber), 25m from Brewery Antiques/Western Montana Fur Center place points at 125 W Commercial; size = 3-bay front x 5-bay length + south addition"],
 {'stories':2,'materials':'brick, concrete foundation','roof':'flat tar, stepped parapet','style':'Commercial Style 1916','features':'3 bays wide x 5 long, brick pilasters per bay, diamond brick panel in parapet each bay, pair 6/6 upper windows per front bay, central entry (ex garage doors), display windows west, overhead door east, 2-story south brick addition','quotes':['blocky, rectangular, two-story, brick, commercial building','stepped parapet wall and is three bays wide and five bays long','central bay slightly projects'],'label':None}),
'87002306':('Silver Bow','silver_bow','a7234907-c2eb-48f1-b079-4cae883250be',None,
 ["Nearest a7234907 (14.7m, 1261.8m2, 39.4x31.8m rectangle, ML h4.78) accepted assumptive: contains 45 West Greenwood Avenue (listed 45 E Greenwood); rectangle merges 1917 school + 1955 rear extension, gable projections not traced",
  "Other candidates are S Colorado St houses 25m+, no school scale/address"],
 {'stories':1,'materials':'polychromated brick veneer, white terra cotta trim, concrete foundation','roof':'slate intersecting gables, main E-W + 3 N-S gables','style':'Collegiate Gothic 1917','features':'south central gable entry recessed terra-cotta surround, mock towers crenelated parapets flanking gables, 10/10 + 8/8 windows terra-cotta trim, terra-cotta bands/caps, 2 chimneys, 1955 flat rear extension','quotes':['one-story, polychromated brick-veneer Collegiate Gothic style structure','slate roof of intersecting gables','south facade contains the main entry in the central gable end','flanking the gable end are two mock towers with white crenelated parapets'],'label':None}),
'97000974':('Liberty','liberty','451c5ce3-c95a-4d07-b360-aef9163d4d26',None,
 ["451c5ce3 (9.2m, 148.2m2, 16.6x8.9m, named Liberty County Museum, museum place inside) accepted: nomination church is now Liberty County Museum (photo gable lettering), east front, long axis E-W",
  "ad627638 (72m2) / bb15ec6e (156m2) / 38f29ff5 rejected: adjacent museum-complex/other buildings, no name/place inside",
  "370aa5c4 (283m2, First Episcopal Methodist Church place at edge) rejected: larger later church building east across Madison Ave, not the museum church"],
 {'stories':1,'materials':'wood lap siding/clapboard, raised concrete basement 1947','roof':'gable, wood shingle','style':'gable-front church 1911, turned east 1947','features':'square bell tower centered on front gable, pyramidal shingled cap, 5 double-hung windows each side (shuttered), east central double doors multipane transom, 4 concrete steps, squared-off vestibule front','quotes':['one story rectangular building with a gable roof','square bell tower centered on the roof gable','five double hung windows on each side','main facade faces east'],'label':None}),
'94000865':('Hill','hill',None,
 "Merged/oversize footprint in latest Overture 2026-12-16.0: 832ac439 (1682.6m2, 61.5x45.6m) contains exact 140 1st Street + Old Station Brewing/Parker's places but also 114/124 1st Street neighbours; station+1958 addition is only part of polygon, footprint-fit <2.5/5, sculpting it would fabricate massing. Held census entry, no model file, needs footprint splitting.",
 ["Nearest b5b8f5a5 (3292m2, 202/228 1st St, Eagles Club etc) and 7a914c89 (2843m2) rejected: merged downtown blocks north/east",
  "832ac439 contains 140 1st Street exact + brewery places at 140 1st, but 1682.6m2 merged polygon also contains 114/124 1st Street; 1939 L station + 30x52ft 1958 addition is a fraction of it",
  "4fe141ac (668m2, 137 2nd St) rejected: south neighbour, no 140 1st address inside"],
 {'stories':1,'materials':'glazed tan brick, darker brown trim, concrete block 1958 addition','roof':'flat','style':'Moderne service station 1939','features':'L-shaped facing east 2nd Ave, ornamental pilasters H-features over doors, diagonal NE office corner wrap windows, 2 service bays east, pump islands','quotes':["1939 building is an 'L' shaped, flat roof structure, facing east along 2nd Avenue",'ornamental pilasters that extend several feet above the windows'],'label':None}),
'97000501':('Custer','custer',None,
 "No defensible footprint in latest Overture 2026-12-16.0: jail is 20ft2in x 12ft (22.5m2); smallest candidate within 250m is 39.8m2 and Ismay Jail place point (167m from NRHP point) has no building within 39.9m (nearest e087ac6e 136.3m2 house-scale, f15adae2 contains 20 Jail House Drive 221.8m2). Tiny jail missing from Overture/ML. Held unmatched census entry, no model file.",
 ["Nearest 99d69411 (306.9m2, 101 S Railroad) / 62e06640 (743.7m2) rejected: town buildings 14-33x jail footprint",
  "Ismay Jail place point 167m from NRHP point: nearest building e087ac6e 39.9m away, 136.3m2; f15adae2 contains 20 Jail House Drive but 221.8m2 - neither is 6.1x3.7m jail",
  "No candidate <39.8m2 within 250m; forcing any would fabricate siting/form"],
 {'stories':1,'materials':'local red brick, concrete slab','roof':'barrel poured concrete, brick false front','style':'square block jail 1909','features':'20ft2x12ft, wall 8ft2, false front 12ft8 above 11ft2 roof arc, south centered door, small barred windows west+north, brick chimney','quotes':['building measures 20\'2\" by 12\'','roof is a barrel form of poured concrete','12\' 8\" false front of brick extends above the 11\' 2\" concrete roof'],'label':None}),
'79001415':('Park','park','137096e0-c8a8-4493-913c-e715e3b14842',None,
 ["Nearest 137096e0 (22.0m, 113.3m2, 14.4x7.8m rotated rectangle, ML h4.38) accepted assumptive: contains 1500 East Callender Street + Krohne John D place inside; end of E Callender = Krohne Island per photo caption",
  "a0e77dd7 (141m2, 1492 E Callender) / 3c56c3ae (1490) rejected: neighbouring houses west"],
 {'stories':1.5,'materials':'rock-faced coursed ashlar sandstone, wood projections','roof':'shingled hip with flat deck + low wooden balustrade','style':'vernacular stone residence c.1910','features':'front gabled bay screened porch below, round-headed window above, back shed porch from eaves, tall windows sides, fountain/orchard grounds not modeled','quotes':['1.5-story rectangular stone structure with a shingled hip roof, which has a flat deck surrounded by a low wooden balustrade','front gabled bay forms a screened porch below. Above is a room lit with a round-headed window'],'label':None}),
'91000422':('Stillwater','stillwater','a43986e2-217a-42a3-8436-6520972b5171',None,
 ["Near-point candidates rejected: 928cf1a6/6c0e9fc4 Park City High School (402/404 1st SE, place inside), 5ba15dd7 contains 322 1st SE - NRHP point offset into SE quadrant/school",
  "Reassigned a43986e2 (272.1m, 163.0m2, 14.5x11.2m rotated rectangle, ML h6.96): contains exact 405 1st Street Southwest (listed 405 SW First St), neighbour sequence 406/415 1st SW confirms; height matches steep dormer peaks"],
 {'stories':1.5,'materials':'wood frame, narrow lapped siding, scalloped shingle gables, rusticated stone foundation','roof':'gable parallel to street (north front), rear wing perpendicular gable, asphalt','style':'Neo-Classical Revival / vernacular 1906','features':'full front porch hipped roof Doric columns spindle balustrade, 3 steep gabled dormers, central entry, polygonal east bay, 1/1 windows, rear wing + enclosed NW wrap porch','quotes':['full porch across the front facade, capped by a series of three steeply-pitched gabled dormers','porch is covered with a projecting hipped roof, supported on wooden Doric columns','shallow, polygonal bay projects from the east side'],'label':None}),
'86002787':('Granite','granite','bf5198c5-d22a-4b76-ad72-fa055368118f',None,
 ["Nearest bf5198c5 (19.9m, 147.9m2, 12.3x11.9m OSM) accepted assumptive: immediately north of 423 Galena Road address point / NRHP point, square 1.5-story brick house plan",
  "0f561426 (206m2, contains 421 Galena Road, long 21.5m N-S plan) rejected: addressed neighbour SW, plan too long for house+garage east breezeway in photo looking NE",
  "Garage east connected by breezeway (text) is not a separate footprint in latest Overture; not modeled"],
 {'stories':1.5,'materials':'brick, rubble stone foundation, asbestos siding bay','roof':'intersecting gable + shed + hipped, wood shingle','style':'Victorian residence 1887','features':'enclosed porch, bay windows, brick chimneys (five listed), 1/1 + 2/2 double-hung, garage east breezeway not in footprint','quotes':['1.5-story brick residence with intersecting gable and shed roofs','features an enclosed porch, bay windows, brick chimney','garage to the east has been connected by a breezeway'],'label':None}),
'82003173':('Lake','lake','f335be51-a1d9-4cfd-a0c6-c22a6251e647',None,
 ["Only 2 buildings in 1km envelope: f335be51 (10.7m, 52.6m2, 8.6x6.0m ML, contains 71450 US Highway 93) accepted assumptive vs ced42b65 (17.0m, 43.4m2) 12m south - duplicate/offset ML trace of same sole surviving building; f335 nearer NRHP point + address inside",
  "Both oversize vs 24x16ft (7.3x4.9m, 35.7m2); ML roof overhang trace, labelled gap. Gravesite parcel 3/8mi east not modeled"],
 {'stories':1,'materials':'channeled log, loose stone foundation, plank gable ends','roof':'steep gable, cedar shakes','style':'Hudson Bay Co log storehouse c.1846','features':'24x16ft, 8ft walls, faces ESE, central east door flanked 2/2 windows, 2 west window openings no sash, no N/S openings, vertical corner posts','quotes':['single story, channeled log structure','measures 24\' x 16\'. It rests upon a loose stone foundation','centrally located door opening flanked by window openings on either side with 2/2 double hung wooden sashes'],'label':None}),
'94000140':('Meagher','meagher','30538335-d35f-4914-a73b-45f4a9df0277',None,
 ["45795924 (310.4m2, named 2 Bassett Brewery) rejected: brewery was at 202 E Main (web search 2026-12-28), west neighbour",
  "Reassigned 30538335 (272.3m2, 28.0x9.7m long rectangle perpendicular to Main, OSM): east of brewery in 202/206/210 sequence (Strand Theater 210 east), 206 E Main address point 6.5m north of front, Red Ants Pants place at 206 E Main 8.2m - Red Ants opened in historic Wellman Block per 2019 WSS survey",
  "78e76e5b merged Mathis Food Farm block west rejected"],
 {'stories':2,'materials':'common-bond red brick, stone foundation, stuccoed west wall','roof':'gable behind false front, ribbed metal','style':'Western Commercial, 1911 remodelled front','features':'north front recessed central entry, large display windows amethyst transoms, 4 second-story 1/1 windows segmental arches stone lintels (outer narrower), ornate metal cornice semi-elliptical pediment WELLMAN BLOCK 1911 ball finials, south rear stair + engaged chimney','quotes':['long rectangular massing is set perpendicular to the street facing north','ornate metal cornice with a semi-elliptical central pediment','name \"WELLMAN BLOCK/1911\" is arranged in the pediment'],'label':None}),
'11000951':('Jefferson','jefferson','1d73ca6e-0436-431b-aee1-d4a6937914ff',None,
 ["Near-point Whitehall St houses (17-53m, 109-157m2) rejected: residential, NRHP point offset ~170m north of Legion/Main corner",
  "Reassigned 1d73ca6e (166.7m, 608.3m2 stepped polygon 37.0x25.0m, ML h6.11): NW corner Legion Ave/Main St, south facade Legion, east facade Main, size vs ~10,000sqft 2-story hotel + 1919/29/41 additions; canted SE entry corner not traced by ML",
  "f0c5ae09 (1314.6m2, contains 111-123 W Legion) rejected: merged Legion block west"],
 {'stories':2,'materials':'brick, concrete foundation, metal flashing parapet','roof':'flat, corbelled parapet south+east','style':'Western Commercial hotel 1913 + additions 1919/1929/1941','features':'45deg canted SE entry dogtooth brick, arched 1/1 windows triple rowlock arches, south 4 arched upper windows + large storefront openings metal awnings, east 5 upper windows, additions north/west','quotes':['classic two-story, two-part Western Commercial brick building','northwest corner of Legion Avenue and Main Street','45-degree canted, dogtooth brick wall provides an interesting quality to the building\'s original main entrance at the southeast corner'],'label':'Photos PDF not digitized (PNG placeholder); Text PDF historic/current photos viewed as substitute'}),
}
order=list(D.keys())
# candidate lookup for top5
allc={}
for ref,rec in phase['records'].items():
    allc[ref]=list(rec['candidates'])
for ref,d in phase1b.items():
    seen={c['gers'] for c in allc.get(ref,[])}
    for e in d.get('keywordHits',[]):
        if e['gers'] not in seen: allc[ref].append({**e,'distanceM':e.get('distToNrhpM')})
for c in json.load(open(ROOT/'conflation/missoula-singles-churn/00001522-nearplace.json')):
    if c['gers'] not in {x['gers'] for x in allc['00001522']}: allc['00001522'].append({**c,'distanceM':None})
by_county={}
for ref in order:
    county,slug,gers,held_reason,rejection,evidence=D[ref]
    by_county.setdefault(slug,[]).append(ref)
for slug,refs in by_county.items():
    idx_path=ROOT/f'models/montana/{slug}/index.yaml'
    idx=yaml.safe_load(open(idx_path))
    for ref in refs:
        county,_,gers,held_reason,rejection,evidence=D[ref]
        rec=phase['records'][ref]; q=rec['queue']
        key=gers or f'unmatched-{ref}'
        if key in idx['models'] or any(ref in (e.get('nrhpRefs') or []) for e in idx['models'].values()):
            print('skip existing',ref); continue
        cand=next((c for c in allc[ref] if c['gers']==gers),None)
        top5=[{k:c.get(k) for k in ('gers','distanceM','distToNrhpM','areaM2','widthM','depthM','height','name','sources','geometry','nearAddresses','nearPlaces','hits')} for c in allc[ref][:5]]
        held=gers is None
        entry={'gersId':gers,'nrhpRefs':[ref],'status':'held' if held else 'queued','publishable':False,
          'held':held,'heldReason':held_reason,'heldRefs':[ref] if held else [],'staleHeldReason':None,
          'county':county,'countySlug':slug,'alsoInCounties':[],'modelFile':None,'modelPath':None,'bytes':None,'sha256':None,'web':[],
          'metadata':{
            'nrhp':{'ref':ref,'name':q['name'],'category':'building','address':q['address'],'city':q['city'],'county':county,'state':'Montana','lon':q['lon'],'lat':q['lat'],'listed':q.get('certDate'),'description':q.get('description'),'contributingBuildings':q.get('contributingBuildings'),
                    'nominationTextUrl':q['nominationTextUrl'],'nominationPhotosUrl':q['nominationPhotosUrl'],'nrhpUrl':q['nrhpUrl']},
            'match':{'status':'unmatched' if held else 'matched','gers':gers,'tier':q.get('tier'),'queueScore':q.get('score'),
                     'distanceM':(cand.get('distanceM') or cand.get('distToNrhpM')) if cand else None,'areaM2':cand.get('areaM2') if cand else None,
                     'assumptive':True,'evidence':rejection,'candidates':top5,
                     'overtureRelease':phase['release'],'bounds':rec['envelope1km'],'expansionM':1000},
            'evidence':{k:v for k,v in evidence.items() if k!='label'}|{'materialsLinks':[q['nominationTextUrl'],q['nominationPhotosUrl'],q['nrhpUrl']],
                        'cache':[f'conflation/missoula-singles-churn/cache/{ref}-Text.pdf',f'conflation/missoula-singles-churn/cache/{ref}-Photos.pdf'],
                        'label':evidence.get('label'),'readViewed':'Section 7 text read (pdftotext) + photo pages viewed (pdftoppm contact sheets) 2026-12-28'},
            'model':{'status':'held' if held else 'queued','file':None,'iterations':0,'reviewer':None},
            'provenance':{'method':'Phase1 Missoula+singles churn 2026-12-28: per-target NRHP point +1km envelopes, latest Overture via STAC range-read (buildings/addresses/places), candidate rejection/reassignment by address-inside/size/name/place convergence (phase1b keyword search)','phase1':'conflation/missoula-singles-churn/phase1.json','phase1b':'conflation/missoula-singles-churn/phase1b.json'}}}
        idx['models'][key]=entry
        print('added',slug,ref,key,entry['status'])
    idx['overtureLatest']=phase['release']
    idx.setdefault('pipelineChurn',{})['missoulaSingles2026-12-28']={'scope':'Missoula 2 + single-county Tier B remaining (11 singles; 13 total, all Tier B)','expansionM':1000,'crs':'WGS84; metric EPSG:32612','phase1':'conflation/missoula-singles-churn/phase1.json','envelopes':{r:phase['records'][r]['envelope1km'] for r in refs}}
    models=idx['models']
    idx['counts']={'entries':len(models),'finished':sum(e['status']=='finished' for e in models.values()),
     'held':sum(e['status']=='held' for e in models.values()),'queued':sum(e['status']=='queued' for e in models.values()),
     'publishableRefs':sum(len(e.get('web') or []) or (len(e['nrhpRefs']) if e['publishable'] else 0) for e in models.values())}
    with open(idx_path,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
    print(slug,idx['counts'])
