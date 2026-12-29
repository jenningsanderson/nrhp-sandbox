import json,yaml,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
phase=json.load(open(ROOT/'conflation/tierc-t2/phase1.json'))
pb=json.load(open(ROOT/'conflation/tierc-t2/phase1b.json')); pc=json.load(open(ROOT/'conflation/tierc-t2/phase1c.json')); pd=json.load(open(ROOT/'conflation/tierc-t2/phase1d.json'))
# ref: gers,status,eave,total,assumptive,scores,ev,rej,gaps,held,srcKey
INFO={
'83001063':dict(gers='456c7b5a-4c07-460f-8112-227f54caeade',status='finished',eave=5.5,total=8.35,assumptive=True,src='83001063',
 scores=dict(massingRoof=3,openingsBays=3.5,features=3.5,materials=3.5,footprintFit=3),
 ev=dict(stories=2,materials='wood frame, shiplap 1st story, patterned shingles above, wood shingle roof',roof='gable apex N/S, E hip dormer 2 DH, W shed dormers, rear W smaller gable',style='Queen Anne Shingle ca.1896',features='U-veranda E lathed posts, N/S tall DH 2x2/story, circular attic windows N/S, brick chimney; bath cottage 10x12 N/rear not modeled',quotes=['two story, basically rectangular building, approximately 24 x 30 feet, with a U-shaped veranda to the east','small circular window is beneath the peak on the north and south ends']),
 rej=["No building within 555m of queue point; hatchery cluster 600-950m N. Nearest 858b52a6 (324.5m2, contains 9850 Fish Hatchery Rd) and c13811f9 (390.3m2, 9900 Fish Hatchery Rd) rejected oversize hatchery buildings",
      "Reassigned 456c7b5a (786m, 150.7m2 17.2x9.4 E-W, h7.1, contains 4054 Bridger Canyon Rd vs nomination 4050): E-W extent = rear 12x20 addition + 24x30 main + E veranda merged, height 2-story. Assumptive",
      "1f18e689 (70.6m2) and fa01a93c (66.7m2, h4.6) house-size rejected: no address, S of complex, height too low/no height for 2-story house; 18a151ae (205m2, 4056 Bridger Canyon, MOSS place) rejected oversize long bar"],
 gaps=['Assumptive reassignment 786m N of queue point; verify superintendent house identity in field/OSM','Bath cottage contributing building not modeled (no defensible separate footprint)','Veranda U-wrap simplified to E porch; colours from B/W photos']),
'87002321':dict(gers='eb99ee1f-86e8-4e03-a1f1-6ac6f66e0eca',status='finished',eave=5.8,total=8.5,assumptive=False,src='87002321-utm',
 scores=dict(massingRoof=3.5,openingsBays=3.5,features=3.5,materials=4,footprintFit=3),
 ev=dict(stories=2,materials='brick bearing wall, rubble foundation, shingle gables',roof='trigabled, blue asphalt shingles, overhanging eaves enclosed soffits',style='Queen Anne vernacular 1889',features='L-plan, hipped porch in ell pedimented gable overdoor 6 turned posts, segmental arches, shutters, central brick chimney, rear shed addition; barn non-contributing not modeled',quotes=['fine trigabled vernacular house with Queen Anne detailing','hipped roofed open porch in the interior joint of the ell']),
 rej=["Queue point 18.1km W of nomination UTM 12/497420/5058750 (Churchill/Anderson Rd candidates rejected, wrong site)",
      "Corrected +1km envelope at nomination UTM: eb99ee1f CONTAINS exact 506 North Bozeman Avenue address point, 135.9m2; square footprint = L-plan+porch+rear addition merged. Identity not assumptive"],
 gaps=['L-plan ell filled in Overture square footprint; porch/trigable read approximated','Greenhouse addition S (1987, under construction) not modeled','Colours: blue roof from text, brick from photo/text']),
'81000347':dict(gers='ea10ed56-b90a-4167-886f-460bf7b1b21c',status='finished',eave=3.5,total=6.3,assumptive=True,src='81000347',
 scores=dict(massingRoof=3.5,openingsBays=3.5,features=3.5,materials=3.5,footprintFit=3),
 ev=dict(stories=1,materials='frame, clapboard covered white wood shingles',roof='gable-ended',style='enclosed vestibule type E schoolhouse 1887/1920s',features='enclosed entry vestibule N, window band relocated W wall, privies S not modeled, community center',quotes=['enclosed entry vestibule was added to the north side','clapboard siding has been covered with white wood shingles']),
 rej=["Place 'Lower Bridger School' inside 3c228c9d (453.4m2, 7003 Bridger Canyon Rd, 855m N of queue pt) rejected as root: expanded fire hall/community building, oversize merged vs one-room school",
      "Reassigned ea10ed56 (965m, 127.5m2 11.2x14.6, 7001 Bridger Canyon Rd, 150m NW of place point): only school-scale building at Kelly Canyon corner. Assumptive",
      "Nearest a1b7e48b (98m, 64.8m2) rejected: no name/address convergence, S of corner site"],
 gaps=['Assumptive reassignment to 7001 Bridger Canyon; verify school vs house in field/OSM','Footprint larger than photo school (ML merge/privies?)','Privies S not modeled']),
'81000356':dict(gers='f4a42f41-0ba5-466f-9c07-4597d85349bf',status='held',eave=3.7,total=6.4,assumptive=True,src='81000356',
 scores=dict(massingRoof=2.5,openingsBays=3,features=3,materials=3.5,footprintFit=2),
 ev=dict(stories=1,materials='frame clapboard',roof='gable-ended, entry gable S',style='Plew plan schoolhouse 1922',features='6 large windows N, transoms+basement entry W, S entry door flanked 2 windows, 1965 classroom addition E',quotes=['Six large windows are located on the north wall','In 1965, a classroom addition was attached to the east wall']),
 rej=["Nearest f4a42f41 (55m, contains 7777 Chapman Rd) identity plausible BUT 518.5m2 29.7x40.6 merged/expanded bar >> historic main+1965 addition in photo; judge footprint-fit 2/5 <2.5, sculpted model HELD",
      "2ef05c75 (130m, 236.6m2, Gooch Hill Rd addresses) rejected: no school name/address convergence"],
 gaps=['HELD footprint-fit 2/5: merged/expanded polygon cannot root 1922 form','Needs footprint split (historic core vs later expansion) or field verification'],
 held='Footprint f4a42f41 518.5m2 merged/expanded bar vs one-room 1922 school + 1965 addition in nomination photo; identity plausible (55m, 7777 Chapman Rd) but footprint-fit 2/5, sculpted model held from manifest pending footprint split/rematch.'),
'82003167':dict(gers='b02963a9-c090-4baa-8559-db3501a42edb',status='finished',eave=2.95,total=5.35,assumptive=True,src='82003167-corrected',
 scores=dict(massingRoof=4,openingsBays=3.5,features=3.5,materials=4,footprintFit=3.5),
 ev=dict(stories=1.5,materials='hand-hewn logs dovetail notches mortar chinking, concrete chimneys',roof='straight gable, wood shingles N asphalt S, shed dormer over stair',style='log homestead ca.1905',features='38x17ft main, shed porch front stoop, 10x17 lean-to N, chimneys both ends; 12x16 round-log cabin not modeled',quotes=['one and a half story log home','rectangular building, 38 x 17 feet','logs, hand hewn to a flat surface and joined with dove-tail notches']),
 rej=["Queue point 1.9km W of museum site (2110 Spotted Elk); nearest 43199d06 cabin-scale 27.5m2 there rejected wrong site",
      "Corrected +1km envelope at museum coords: museum place inside 2c16562e (517.5m2, Crail Ranch Dr condos) rejected merged condos",
      "Reassigned b02963a9 (78m from museum coords, 68.5m2 12.2x5.9): only small long rectangle near museum, dims = 38x17ft main + N lean-to. Assumptive"],
 gaps=['Assumptive size/site reassignment in corrected envelope; verify main house vs other cabins','Older 12x16 cabin contributing building not modeled (no defensible separate footprint)','Lean-to merged into footprint, not read separately']),
'81000364':dict(gers='9efa0320-f513-4814-a681-ca7fe9061d3c',status='held',eave=3.7,total=5.9,assumptive=True,src='81000364',
 scores=dict(massingRoof=3,openingsBays=3,features=3.5,materials=3.5,footprintFit=2),
 ev=dict(stories=1,materials='frame stucco (cement company product)',roof='gable, small enclosed cupola over E door',style='double-length gable school 1911+1914 addition',features='6 windows S original, 1914 addition 3 large bays+small window S, centered doors E',quotes=['double length, gable ended, rectangular form','addition has a centered door on the east side with a small enclosed cupola above']),
 rej=["Nearest 9efa0320 (52m, 65.8m2) + d6d00dec (70m, 39.8m2 W) are ML split fragments of double-length school; neither roots whole form. Sculpted on 9efa, judge footprint-fit 2/5 HELD pending footprint merge/redraw",
      "380d8cb0/d122caa3 (>1100m2 S) rejected: Trident cement plant industrial scale"],
 gaps=['HELD footprint-fit 2/5: split footprint, model is E fragment only','Needs footprint merge of 9efa+d6d0 or redraw'],
 held='Latest Overture splits double-length Trident School into 9efa0320 (65.8m2) + d6d00dec (39.8m2); sculpted fragment footprint-fit 2/5, held from manifest pending footprint merge/redraw.'),
'81000342':dict(gers='97b650fc-683d-442c-950d-b1b2fee2aac0',status='finished',eave=3.7,total=6.5,assumptive=True,src='81000342',
 scores=dict(massingRoof=4,openingsBays=3.5,features=4,materials=3.5,footprintFit=3.5),
 ev=dict(stories=1,materials='balloon frame, concrete block foundation',roof='gable, large enclosed cupola S gable end',style='rectangular balloon frame type D 1906',features='central recessed door S, basement stair S, community center',quotes=['rectangular, balloon framed schoolhouse with a central recessed door on the southern wall','south end of the gable is terminated by a large enclosed cupola']),
 rej=["Nearest 53be3da9 (123m, 167m2) rejected: place Touch of Health inside, business/house",
      "Reassigned 97b650fc (124m, 100.9m2 8.7x12.0, contains 13685 Springhill Rd, place Reese Creek Community Center 26.9m): name/use convergence with text community center. Assumptive point offset"],
 gaps=['Assumptive point-offset reassignment; community-center place convergence strong','Cupola glazing simplified']),
'81000344':dict(gers=None,status='held',eave=None,total=None,assumptive=True,src='81000344',
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1,materials='balloon frame',roof='gable-ended',style='gable balloon frame type B 1901',features='3 windows N+S walls, door E decorative half-circle above, back door W to gable privy, larger two-room school across road',quotes=['three evenly spaced windows on both the north and south walls','larger two room school house across the road']),
 rej=["Nearest 8ad81aeb (109m, 168.2m2, contains 26600 Bridger Canyon Rd) rejected: larger building NE, consistent with 1921 third/two-room school across road, not 1901 building",
      "1c76b102 (151m, 112.2m2) and 63255c2c (187m, 88.5m2 L) NE cluster rejected: no name/address convergence; local history (sedanmontana.net) says 1901 second schoolhouse became teacherage and was sold/moved in 1988, so no defensible footprint at original site in latest Overture. Held unmatched census, no model"],
 gaps=['Held unmatched; 1901 building reportedly moved 1988, present location not in envelope evidence'],
 held='No defensible footprint: nearest addressed building is larger two-room/third school across road; 1901 Sedan School reportedly moved 1988 (local history), NE cluster candidates have no name/address convergence. Held unmatched census entry, no model file.'),
'81000360':dict(gers='c8abf2d5-f5b5-4761-8182-891cabc2731c',status='finished',eave=3.7,total=6.4,assumptive=True,src='81000360',
 scores=dict(massingRoof=4,openingsBays=3.5,features=4,materials=3.5,footprintFit=3.5),
 ev=dict(stories=1,materials='frame',roof='gable, open cupola W end',style='balloon frame type D 1902',features='central recessed door E, window band, community center',quotes=['central door of this building has been recessed on the east wall','open cupola appears on the west end of the roof']),
 rej=["Nearest 5f8ce319 (247m, 155.7m2, 1525 Dry Creek School Rd near) rejected: no school place, house cluster",
      "Reassigned c8abf2d5 (549m E, 123.7m2, CONTAINS 1030 Dry Creek School Road, place Dry Creek School 18.5m): name+road convergence. Assumptive point offset only"],
 gaps=['Queue point 549m W of school; identity convergence strong','Open cupola posts simplified']),
'66000433':dict(gers=None,status='held',eave=None,total=None,assumptive=False,src='66000433',
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=0),
 ev=dict(stories=None,materials='n/a site',roof='n/a',style='National Historic Landmark site',features='confluence Jefferson/Madison/Gallatin forming Missouri River, Lewis & Clark 1805, state park/farm land; no historic building described',quotes=['Three Forks, comprising the present day Jefferson, Madison and Gallatin Rivers, form the Missouri River']),
 rej=["Site/landmark, not a building: nomination describes river confluence, no extant historic building to root in a footprint. Nearest buildings Old Town Rd/Three Forks town rejected, not forced. Held unmatched census (tier S), no model"],
 gaps=['Held site census entry; building model not applicable'],
 held='Three Forks of the Missouri is a site/landmark (river confluence), no historic building in nomination; held unmatched census entry tier S, no model file, candidates not forced.'),
'81000358':dict(gers=None,status='held',eave=None,total=None,assumptive=True,src='81000358',
 scores=dict(massingRoof=0,openingsBays=0,features=0,materials=0,footprintFit=1),
 ev=dict(stories=1,materials='peeled log, half-lap/tenon notching vertical corner boards, mud chinking',roof='gable, enclosed entry porch',style='homestead cabin school pre-1896/1902',features='window centered N+S, central door E, wood stove near entry, abandoned 1946',quotes=['one story, detached log building with a gable roof','window centered on both the north and south walls with a central door on the east wall']),
 rej=["Only 8 buildings in +1km envelope, all 773m+ ENE ranch cluster (2750/2749 Spanish Creek Rd addressed houses/barns); 833d4d68 33.4m2 cabin-scale there rejected: no name/address convergence, forcing would fabricate siting",
      "GNIS historical school coords envelope also nearest 565m (same cluster). Log school likely demolished/not in Overture ML. Held unmatched census, no model"],
 gaps=['Held unmatched; needs field/OSM verification whether log school extant'],
 held='No defensible footprint in latest Overture: only ranch cluster 773m+ ENE, no candidate converges with log school; GNIS-coordinate envelope likewise empty near point. Held unmatched census entry, no model file.'),
'83001068':dict(gers='39ab8cd8-1c1b-4b68-a8ff-c4e8220577a9',status='finished',eave=3.5,total=6.0,assumptive=True,src='83001068',
 scores=dict(massingRoof=4,openingsBays=4,features=4,materials=3.5,footprintFit=4),
 ev=dict(stories=1,materials='wood frame shiplap, concrete foundation',roof='gable-ended, vestibule gable E',style='enclosed vestibule type E 1900/1920s form',features='enclosed entry vestibule E, window band one side (S), privies W not modeled',quotes=['wood frame, gable ended school house with ship lap siding','enclosed entry vestibule has been added to the east wall','band of windows on one side of the building only']),
 rej=["Nearest 32c23a48/d2c7ce11 (348/360m, 10900 Buffalo Jump Rd) rejected farm cluster",
      "Reassigned 39ab8cd8 (460m W, 100.2m2 14.7x7.1, CONTAINS 10975 Buffalo Jump Rd, place Old Madisson Valley School House 0.9m): definite name/address convergence. Queue tier N noted"],
 gaps=['Queue point 460m E; identity convergence definite','Privies W not modeled']),
}
idx_path=ROOT/'models/montana/gallatin/index.yaml'; idx=yaml.safe_load(open(idx_path))
for ref,info in INFO.items():
 q=phase['records'][ref]['queue']; gers=info['gers']; key=gers or f'unmatched-{ref}'
 if key in idx['models'] or any(ref in (e.get('nrhpRefs') or []) for e in idx['models'].values()):
  print('skip existing',ref); continue
 srcdata=pd if info['src'].endswith('corrected') else pb
 cand=next((c for c in srcdata['records'][info['src']]['candidates'] if c['gers']==gers),None)
 top=[]
 for c in srcdata['records'][info['src']]['candidates'][:5]:
  j=pc['records'].get(ref,{}).get('joins',{}).get(c['gers'],{}) if not info['src'].endswith(('corrected','utm')) else {}
  top.append({k:c.get(k) for k in ('gers','distanceM','areaM2','widthM','depthM','height','name','sources','geometry','alreadyInIndexCounty')}|
             {'nearAddresses':c.get('nearAddresses',j.get('nearAddresses',[])),'nearPlaces':c.get('nearPlaces',j.get('nearPlaces',[]))})
 if cand and all(t['gers']!=gers for t in top):
  j=pc['records'].get(ref,{}).get('joins',{}).get(gers,{})
  top.append({k:cand.get(k) for k in ('gers','distanceM','areaM2','widthM','depthM','height','name','sources','geometry','alreadyInIndexCounty')}|
             {'nearAddresses':cand.get('nearAddresses',j.get('nearAddresses',[])),'nearPlaces':cand.get('nearPlaces',j.get('nearPlaces',[]))})
 held=info['status']=='held'; model_path=f'models/montana/gallatin/models-by-gers/{gers}.gltf' if gers else None
 data=(ROOT/model_path).read_bytes() if gers and (ROOT/model_path).exists() else None
 sha=hashlib.sha256(data).hexdigest() if data else None
 lonlat=cand['centroid'] if cand else [q['lon'],q['lat']]
 entry={'gersId':gers,'nrhpRefs':[ref],'status':info['status'],'publishable':not held,'held':held,
  'heldReason':info.get('held'),'heldRefs':[ref] if held else [],'staleHeldReason':None,
  'county':'Gallatin','countySlug':'gallatin','alsoInCounties':[],
  'modelFile':f'models-by-gers/{gers}.gltf' if gers else None,'modelPath':model_path,
  'bytes':len(data) if data else None,'sha256':sha,
  'web':[] if held else [{'ref':ref,'name':q['name'],'city':q['city'],'county':'Gallatin','address':q['address'],
    'lon':lonlat[0],'lat':lonlat[1],'gers':gers,'manual':True,'assumptive':info['assumptive'],
    'eave':info['eave'],'total':info['total'],'bytes':len(data),'path':model_path,'iterations':3,
    'gaps':info['gaps'],'materials':{'text':q['nominationTextUrl'],'photos':q['nominationPhotosUrl'],'asset':q['nrhpUrl']}}],
  'metadata':{
   'nrhp':{'ref':ref,'name':q['name'],'category':'site' if ref=='66000433' else 'building','address':q['address'],'city':q['city'],'county':'Gallatin','state':'Montana','lon':q['lon'],'lat':q['lat'],'listed':q.get('certDate'),'description':q.get('description'),'contributingBuildings':q.get('contributingBuildings'),
           'nominationTextUrl':q['nominationTextUrl'],'nominationPhotosUrl':q['nominationPhotosUrl'],'nrhpUrl':q['nrhpUrl']},
   'match':{'status':'unmatched' if gers is None else 'matched','gers':gers,'tier':q.get('tier'),'queueScore':q.get('score'),
            'distanceM':cand['distanceM'] if cand else None,'areaM2':cand['areaM2'] if cand else None,
            'assumptive':info['assumptive'],'evidence':info['rej'],'candidates':top,
            'overtureRelease':phase['release'],'bounds':phase['records'][ref]['envelope1km'],'expansionM':1000,
            'candidateSource':info['src']},
   'evidence':{**info['ev'],'materialsLinks':[q['nominationTextUrl'],q['nominationPhotosUrl'],q['nrhpUrl']],
               'cache':[f'conflation/tierc-t2/cache/{ref}-Text.pdf',f'conflation/tierc-t2/cache/{ref}-Photos.pdf'],
               'label':None,'readViewed':'Nomination/inventory text read (pdftotext) + photo pages viewed (pdftoppm sheets) 2026-12-28'},
   'model':{'status':info['status'],'file':model_path,'bytes':len(data) if data else None,'sha256':sha,
            'iterations':3 if gers else 0,'eaveHeightM':info['eave'],'totalHeightM':info['total'],
            'script':f'pipeline/manual/{ref}.py' if gers else None,'review':f'pipeline/manual-review/{ref}-REVIEW.md',
            'reviewer':'same-agent critical judge second/third pass (depth 2/2, cannot spawn separate reviewer; NOT independent review)',
            'scores':info['scores'],'gaps':info['gaps']},
   'provenance':{'method':'Tier C tranche 2 Gallatin 2026-12-28: per-target NRHP point +1km envelopes, latest Overture via STAC actual fetch (buildings/addresses/places phase1+1b all-envelope+1c joins; corrected-center envelopes phase1d/UTM where queue point demonstrably wrong), candidate rejection/reassignment, claimed GERS excluded; MANUAL bespoke from nomination text read + photos viewed, rooted in latest Overture footprint, render-vs-photo iteration x3 incl same-agent critical judge; no generic generator, no photo textures, no Overpass' if gers else 'Tier C tranche 2 Gallatin 2026-12-28: per-target +1km envelope (+corrected/GNIS envelope where noted), latest Overture via STAC actual fetch, candidate rejection; held unmatched, no sculpt (footprint/site not defensible)',
                 'phase1':'conflation/tierc-t2/phase1.json','phase1b':'conflation/tierc-t2/phase1b.json','phase1c':'conflation/tierc-t2/phase1c.json','phase1d':'conflation/tierc-t2/phase1d.json',
                 'overtureRelease':phase['release'],'renders':[f'pipeline/manual-review/{ref}-render{i}.png' for i in (1,2,3)] if gers else []}}}
 idx['models'][key]=entry; print('added',ref,info['status'],len(data) if data else None)
 scores=info['scores']; mean=round(sum(scores.values())/len(scores),2)
 iter_lines=(['render1 initial sculpt from text/photos, rooted in chosen footprint',
              'render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: dormer/porch/vestibule/cupola/viewpoint)',
              'render3 JUDGE same-agent: re-render vs photo viewpoint, scores below'] if gers else
             ['No sculpt: footprint/site not defensible in latest Overture, forcing candidate would fabricate siting/form'])
 lines=[f"# {ref} {q['name']} — REVIEW (Tier C tranche 2 Gallatin 2026-12-28)","",
  f"Match: {entry['metadata']['match']['status']} GERS {gers} assumptive={info['assumptive']} tier {q.get('tier')} distanceM {entry['metadata']['match']['distanceM']}",
  "Evidence: "+"; ".join(info['rej']),"",
  f"Nomination: {q['nominationTextUrl']} | {q['nominationPhotosUrl']} (cache conflation/tierc-t2/cache/{ref}-*.pdf, text read, photos viewed)","",
  "## Iterations"]+[f"- {x}" for x in iter_lines]+["",
  "## Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)",
  f"Scores /5: {scores} mean {mean}. Footprint-fit >=2.5 required to publish.","","## Gaps"]+[f"- {x}" for x in info['gaps']]+["",
  f"Result: {info['status']}"+(f" {model_path} bytes={len(data)} sha256={sha}" if data and not held else f" — {info.get('held')}")]
 (ROOT/f'pipeline/manual-review/{ref}-REVIEW.md').write_text("\n".join(lines)+"\n")
idx['overtureLatest']=phase['release']
idx['pipelineChurnTierCT2Gallatin']={'date':'2026-12-28','refs':list(INFO),'expansionM':1000,'crs':'WGS84; metric EPSG:32612','phase1':'conflation/tierc-t2/phase1.json'}
models=idx['models']
idx['counts']={'entries':len(models),'finished':sum(e['status']=='finished' for e in models.values()),
 'held':sum(e['status']=='held' for e in models.values()),'queued':sum(e['status']=='queued' for e in models.values()),
 'publishableRefs':sum(len(e.get('web') or []) or (len(e['nrhpRefs']) if e['publishable'] else 0) for e in models.values())}
with open(idx_path,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
print('gallatin',idx['counts'])
