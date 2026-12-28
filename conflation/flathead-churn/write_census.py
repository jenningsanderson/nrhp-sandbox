#!/usr/bin/env python3
"""Add Flathead churn census entries (queued/held) to county index.yaml."""
import json, yaml
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
phase = json.load(open(ROOT/'conflation/flathead-churn/phase1.json'))
idx_path = ROOT/'models/montana/flathead/index.yaml'
idx = yaml.safe_load(open(idx_path))
order = ['84002465', '88001093', '85003235', '94000877']
chosen = {'84002465': '7b9a53f6-0049-4412-bb6b-9751b74d19f8',
          '88001093': '5e5cbbce-373a-4a8e-9880-85e03e1e822c',
          '85003235': 'b5a98058-f105-4f04-972f-6d07de800cc7',
          '94000877': '16912760-fe3b-4e74-847e-8563b27576fc'}
rejection = {
 '84002465': [
   "Nearest 7b9a53f6 (15.0m, residential/cabin, 20.7x11.1m, 229.5m2) accepted assumptive: contains address 489 Grist Road; long E-W rectangle fits lodge+west clapboard addition+porch in east-elevation photo; no dimensions in Section 7 to contradict it",
   "b0b2b89a (17.8m, 9.1m2 shed) and 873c8517 (24.8m, house, contains 463 Grist Road) rejected: shed scale / neighbouring house address",
   "Studio (contributing #2) is a separate footprint (likely 6c9623ee cabin, 493 Grist Road, 30.7m) and is not modeled; matched building only"],
 '88001093': [
   "Nearest 5e5cbbce (22.7m, 15.9x8.5m, 128.2m2) is the residence by site map (log residence north, log stable south) and contains address 10722 Inside North Fork Road, BUT footprint is ~2.7x the Section 7 core (19x27ft = 5.8x8.2m, 47.7m2) even allowing the east screened porch: oversize/overdrawn footprint",
   "650c6046 (31.3m, 8.0x5.3m) rejected despite matching 19x27ft dimensions: site map places the log stable south of the residence, so this is the stable, not the house",
   "8bf06a1a (127.8m) rejected: already in index for 88001095/86003691 McCarthy, contains McCarthy Homestead Cabin place",
   "Result: matched-assumptive but HELD for footprint rematch/splitting; evidence-form model sculpted centred in footprint, excluded from manifest (footprint-fit <2.5)"],
 '85003235': [
   "Nearest b5a98058 (26.8m, 534.5m2, 3 floors, h7.04) accepted assumptive: name LOGE Glacier (inn's current brand), contains 290 Izaak Walton Inn Road address and Loge Glacier/Izaak Walton Inn places; long rectangular hotel massing fits 2.5-story inn",
   "fd195d81 (47.1m, 62.9m2 ML rectangle) and da243670 (77.6m, 268.6m2) rejected: outbuilding scale / no inn name or address, south of inn"],
 '94000877': [
   "Nearest 92f201b6 (11.8m, 1491.4m2 merged commercial block, contains 111 1st Avenue East) rejected: oversize/merged, wrong address, not a cottage filling station",
   "bfb6dd07 (20.8m, 873.6m2, contains 34/38 1st Avenue East) rejected: oversize commercial block, wrong address number",
   "Reassigned 16912760 (31.4m, 111.3m2 commercial/retail, h3.43): contains exact address 35 1st Avenue East (NRHP 35 First Avenue North; narrative places station on 1st Avenue East corridor), cottage-scale footprint fits Tudor Revival station photos"]}
evidence = {
 '84002465': {'stories': 1, 'materials': 'cedar log, mortar chinking, west addition log+frame clapboard, stone/log pier foundation',
   'roof': 'gable, wood shingles, skylight centre ca.1930', 'style': 'rustic log lodge 1916 (studio 1907 separate)',
   'features': 'eight-light casements in pairs/triplets, front porch with branch railings, brick chimney south side stucco-covered, balcony in roof space',
   'quotes': ['one-story cedar log building chinked with mortar', 'addition to the west combines log and frame wall construction and is covered with clapboard siding', 'front porch still retains some of the original railings made from branches']},
 '88001093': {'stories': 2, 'materials': 'peeled log, cement chinking, square-notch corners, concrete foundation (1950s)',
   'roof': 'overhanging gable, sheet metal, log purlins, central stovepipe', 'style': 'two-story log homestead residence 1916-17, 19x27ft',
   'features': 'symmetrical windows 8/1 first floor, 6/1 second; central south entrance gabled overdoor + concrete stoop; east full-width screened porch split-log apron ca.1950; exposed log joists 30in centers',
   'quotes': ['The building measures 19 by 27 feet', 'central entrance on the south facade is marked by a gabled overdoor', 'east entrance is enclosed within a full width screened porch']},
 '85003235': {'stories': 2.5, 'materials': 'wood frame, wide bevel siding first floor, mock half-timbering rough stucco infill upper, poured concrete foundation',
   'roof': 'large overhanging clipped gable, dark brown sheet metal (orig shingle), large shed dormers, knee braces', 'style': 'Craftsman railroad hotel 1939',
   'features': 'two entrances (town/railroad) shed porches gable pediments, massive exterior chimney east facade, interior chimney west roof, regular 6/1 sash, fire escapes both ends, 28 guest rooms',
   'quotes': ['two and one-half story wood frame hotel', 'upper portion is finished with mock half timbering with rough stucco infill', 'large overhanging clipped gable roof broken by large shed roof dormers']},
 '94000877': {'stories': 1, 'materials': 'brick veneer, concrete walls/foundation',
   'roof': 'steeply pitched gabled, wood shingles, lower ends slightly flared', 'style': 'Tudor Revival domestic-style filling station ca.1932',
   'features': 'south elevation diagonal wood siding covering two garage bays, 6/12-light metal windows + picture windows brick sills/lintels, very narrow gable-end windows, south entry half-timbering + patterned brick + CONOCO letter outline, west door vertical boards iron strap hinges',
   'quotes': ['Tudor-style building has a brick veneer and a steeply pitched gabled roof covered with wood shingles', 'windows in the gable ends are very narrow', 'outline where the letters CONOCO used to be mounted']}}
for ref in order:
    rec = phase['records'][ref]; q = rec['queue']
    gers = chosen[ref]
    if gers in idx['models']:
        print('skip existing', gers); continue
    cand = next(c for c in rec['candidates'] if c['gers'] == gers)
    top5 = [{k: c.get(k) for k in ('gers', 'distanceM', 'areaM2', 'widthM', 'depthM',
             'height', 'num_floors', 'subtype', 'class', 'names', 'sources',
             'geometry', 'nearAddresses', 'nearPlaces', 'alreadyInIndex')}
            for c in rec['candidates'][:5]]
    held = ref == '88001093'
    entry = {
      'gersId': gers, 'nrhpRefs': [ref], 'status': 'held' if held else 'queued',
      'publishable': False, 'held': held,
      'heldReason': ('Footprint oversize vs nomination: latest Overture 5e5cbbce is 15.9x8.5m/128.2m2 vs Section 7 residence 19x27ft (5.8x8.2m) + east porch; site map + address confirm it is the residence site, but footprint-fit <2.5. Evidence-form model sculpted, held from manifest pending footprint split/rematch.' if held else None),
      'heldRefs': [ref] if held else [], 'staleHeldReason': None,
      'county': 'Flathead', 'countySlug': 'flathead', 'alsoInCounties': [],
      'modelFile': None, 'modelPath': None, 'bytes': None, 'sha256': None, 'web': [],
      'metadata': {
        'nrhp': {'ref': ref, 'name': q['name'], 'category': 'building',
                 'address': q['address'], 'city': q['city'], 'county': 'Flathead',
                 'state': 'Montana', 'lon': q['lon'], 'lat': q['lat'],
                 'listed': q.get('certDate'), 'description': q.get('description'),
                 'contributingBuildings': q.get('contributingBuildings'),
                 'nominationTextUrl': q['nominationTextUrl'],
                 'nominationPhotosUrl': q['nominationPhotosUrl'], 'nrhpUrl': q['nrhpUrl']},
        'match': {'status': 'matched', 'gers': gers, 'tier': q.get('tier'),
                  'queueScore': q.get('score'), 'distanceM': cand['distanceM'],
                  'areaM2': cand['areaM2'], 'assumptive': True,
                  'evidence': rejection[ref], 'candidates': top5,
                  'overtureRelease': phase['release'],
                  'bounds': rec['envelope1kmBbox'], 'expansionM': 1000,
                  'overallEnvelope1kmBbox': phase['overallEnvelope1kmBbox']},
        'evidence': {**evidence[ref],
                     'materialsLinks': [q['nominationTextUrl'], q['nominationPhotosUrl'], q['nrhpUrl']],
                     'cache': [f'conflation/flathead-churn/cache/{ref}-Text.pdf',
                               f'conflation/flathead-churn/cache/{ref}-Photos.pdf'],
                     'label': None,
                     'readViewed': 'Nomination text read (pdftotext) + photo pages viewed (pdftoppm) 2026-12-28'},
        'model': {'status': 'held' if held else 'queued', 'file': None,
                  'iterations': 0, 'reviewer': None},
        'provenance': {'method': 'Phase1 county churn 2026-12-28: per-target NRHP point envelope +1km (overall 4-point envelope+1km recorded, targets span ~70km, not fetched whole; Gallatin precedent), latest Overture via STAC range-read, candidate rejection/reassignment by address/name/size/site-map convergence',
                       'phase1': 'conflation/flathead-churn/phase1.json',
                       'buildingsFetched': rec['buildingsFetched'],
                       'addressesFetched': rec['addressesFetched'],
                       'placesFetched': rec['placesFetched']}}}
    idx['models'][gers] = entry
    print('added', ref, gers, entry['status'])
idx['overtureLatest'] = phase['release']
idx['pipelineChurn'] = {'date': '2026-12-28',
  'scope': 'Flathead unmatched Tier A/B not in index (4, all Tier B)',
  'overallEnvelope1kmBbox': phase['overallEnvelope1kmBbox'], 'expansionM': 1000,
  'crs': 'WGS84; metric EPSG:32612',
  'method': 'per-target point envelope +1km fetch (Gallatin precedent)',
  'phase1': 'conflation/flathead-churn/phase1.json'}
models = idx['models']
idx['counts'] = {'entries': len(models),
  'finished': sum(e['status'] == 'finished' for e in models.values()),
  'held': sum(e['status'] == 'held' for e in models.values()),
  'queued': sum(e['status'] == 'queued' for e in models.values()),
  'publishableRefs': sum(len(e.get('web') or []) or (len(e['nrhpRefs']) if e['publishable'] else 0) for e in models.values())}
with open(idx_path, 'w') as f:
    yaml.safe_dump(idx, f, sort_keys=False, allow_unicode=True, width=120)
print(idx['counts'])
