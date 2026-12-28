import json, yaml, datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
phase=json.load(open(ROOT/'conflation/big-horn-churn/phase1.json'))
idx_path=ROOT/'models/montana/big_horn/index.yaml'
idx=yaml.safe_load(open(idx_path))
order=['91000371','91000374','91000372','91000380','87001276']
chosen={'91000371':'99c568ec-4dae-4231-bddb-1938cbab10ca','91000374':'0fdda678-7466-4b1a-85fa-10ea1d2ed626',
'91000372':'f4c610a6-cb3e-4819-8491-2ec6257b1754','91000380':'ba3a2eb3-eeb2-415a-941b-2b11e08275e3'}
rejection={
'91000371':["Nearest 4b83757f-c202-4bc7-bd59-7c25961a4192 (8.03m) rejected: contains exact address 611 North Cody Avenue, not 225 W Sixth",
             "Reassigned 99c568ec (8.88m): contains exact address 225 6th Street West; square 12.0x12.7m footprint matches square Craftsman massing"],
'91000374':["Nearest 9adba5ae (12.63m) rejected: no address inside, 416 address 18.1m away, 13.5x10.7m front wider than sides contradicts text (sides longer than front)",
             "24b5f608 (15.62m) rejected: contains 224 North Crawford Avenue",
             "Reassigned 0fdda678 (33.72m from offset NRHP point): exact 416 3rd Street West address point 0.2m from footprint edge; 12.0x16.0m sides-longer-than-front + east sunroom projection matches Section 7"],
'91000372':["Nearest 4b83757f (5.84m, also Boyum nearest) rejected: contains 611 North Cody Avenue; duplicate claim resolved by address",
             "d681b6f1 (8.70m, 51.7m2) rejected: garage-scale, no 217 address",
             "Reassigned f4c610a6 (8.71m): contains exact address 217 6th Street West; 12.2x13.5m rectangle"],
'91000380':["Nearest c4ef3e49 (13.99m, 534.5m2 merged/oversize) rejected: contains 214 North Crow Avenue",
             "Reassigned ba3a2eb3 (16.66m): contains exact address 220 3rd Street West; 11.7x13.5m footprint with SW notch"],
'87001276':["Nearest d860f650 (7.34m, 69.2m2 14.8x7.6m) and 29ac1998 (8.08m, 99.4m2, contains 223 North Helen Street) rejected: Helen Street houses, not square poured-concrete jail",
             "No small square concrete footprint in latest Overture envelope; jail footprint absent/demolished or below ML detection - held unmatched, not forced"]}
evidence={
'91000371':{'stories':1.5,'materials':'weatherboard+shingle, concrete foundation','roof':'gabled wood-shingle (asphalt listed), shed dormers S (2 pairs 4/1) + N','style':'Craftsman 1917','features':'full-width screened S porch under main roof, exposed rafters/knee brackets, W multi-lit windows, small W rear entry c1921, E rear garage contributing (not modeled)','quotes':['square massing, projecting upper-level shed dormers, and ample front porch','House Facing South (photo caption)']},
'91000374':{'stories':1.5,'materials':'clapboard+wood shingle gables/dormers, stucco concrete foundation','roof':'side-gable front (N) + intersecting rear gable, asphalt, exposed rafters','style':'Craftsman','features':'N shed dormer 2 pairs 3/1, E/W rear-gable dormers, flat-roof E sunroom 6/1, centered gabled N vestibule, triple windows flanking, 2 brick corbelled chimneys','quotes':['sides of the house are longer than the front elevation','largest dormer faces front (north)']},
'91000372':{'stories':1.5,'materials':'stucco wood frame, concrete foundation','roof':'gabled asphalt, exposed rafters/knee brackets','style':'Craftsman','features':'S dormer 3x 3/1, N dormer 2x 3/1, gable-end paired 3/1, screened porch under main roof front entry, stucco garage contributing (not modeled)','quotes':['two dormers facing north and south']},
'91000380':{'stories':1.5,'materials':'weatherboard, concrete foundation','roof':'gable wood shingle, exposed rafters/knee brackets','style':'Craftsman','features':'NE+SW gabled dormers 2x 4/1 each, front porch under main roof projecting NW corner screened, decorative brick porch columns, 2 brick corbelled chimneys opposite corners, rear porch','quotes':['front porch ... projects outward at the northwest corner','three exposed corners of the porch have decorative brick columns']},
'87001276':{'stories':1,'materials':'poured concrete','roof':'flat','style':'municipal jail 1930','features':'square, S single metal door, W single small barred window, iron cot inside','quotes':['Square poured concrete structure, with a flat roof']}}
for ref in order:
    rec=phase['records'][ref]; q=rec['queue']
    gers=chosen.get(ref); key=gers or f'unmatched-{ref}'
    if key in idx['models']: print('skip existing',key); continue
    cand=next((c for c in rec['candidates'] if c['gers']==gers),None)
    top5=[{k:c.get(k) for k in ('gers','distanceM','areaM2','widthM','depthM','height','names','sources','geometry','nearAddresses','alreadyInIndex')} for c in rec['candidates'][:5]]
    held = gers is None
    entry={
      'gersId':gers,'nrhpRefs':[ref],'status':'held' if held else 'queued','publishable':False,
      'held':held,'heldReason':('No defensible footprint in latest Overture 2026-12-16.0: nearest candidates are Helen Street houses (223 N Helen inside 29ac1998); square poured-concrete jail footprint absent. Held unmatched census entry, no model file.' if held else None),
      'heldRefs':[ref] if held else [],'staleHeldReason':None,'county':'Big Horn','countySlug':'big_horn','alsoInCounties':[],
      'modelFile':None,'modelPath':None,'bytes':None,'sha256':None,'web':[],
      'metadata':{
        'nrhp':{'ref':ref,'name':q['name'],'category':'building','address':q['address'],'city':q['city'],'county':'Big Horn','state':'Montana','lon':q['lon'],'lat':q['lat'],'listed':q.get('certDate'),'description':q.get('description'),'contributingBuildings':q.get('contributingBuildings'),
                'nominationTextUrl':q['nominationTextUrl'],'nominationPhotosUrl':q['nominationPhotosUrl'],'nrhpUrl':q['nrhpUrl']},
        'match':{'status':'unmatched' if held else 'matched','gers':gers,'tier':q.get('tier'),'queueScore':q.get('score'),
                 'distanceM':cand['distanceM'] if cand else None,'areaM2':cand['areaM2'] if cand else None,
                 'assumptive':True,'evidence':rejection[ref],'candidates':top5,
                 'overtureRelease':phase['release'],'bounds':phase['bbox'],'expansionM':1000},
        'evidence':{**evidence[ref],'materialsLinks':[q['nominationTextUrl'],q['nominationPhotosUrl'],q['nrhpUrl']],
                    'cache':[f'conflation/big-horn-churn/cache/{ref}-Text.pdf',f'conflation/big-horn-churn/cache/{ref}-Photos.pdf'],
                    'label':None,'readViewed':'Section 7 text read (pdftotext) + photo pages viewed (pdftoppm) 2026-12-28'},
        'model':{'status':'held' if held else 'queued','file':None,'iterations':0,'reviewer':None},
        'provenance':{'method':'Phase1 county churn 2026-12-28: envelope of 5 unmatched Tier A/B points +1km, latest Overture via STAC range-read, candidate rejection/reassignment by exact-address-inside-footprint','phase1':'conflation/big-horn-churn/phase1.json'}
      }}
    idx['models'][key]=entry
    print('added',ref,key,entry['status'])
idx['overtureLatest']=phase['release']
idx['pipelineChurn']={'date':'2026-12-28','scope':'Big Horn unmatched Tier A/B not in index (5)','bounds':phase['bbox'],'expansionM':1000,'crs':'WGS84; metric EPSG:32613','buildingsFetched':phase['buildingsFetched'],'addressesFetched':phase['addressesFetched'],'phase1':'conflation/big-horn-churn/phase1.json'}
models=idx['models']
idx['counts']={'entries':len(models),'finished':sum(e['status']=='finished' for e in models.values()),
 'held':sum(e['status']=='held' for e in models.values()),'queued':sum(e['status']=='queued' for e in models.values()),
 'publishableRefs':sum(len(e.get('web') or []) or (len(e['nrhpRefs']) if e['publishable'] else 0) for e in models.values())}
with open(idx_path,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
print(idx['counts'])
