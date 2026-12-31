---
nrhp_ref: '83001377'
name: Laws, Alexander, House
state: delaware
county: kent
city: Leipsic
address: Front and Walnut Sts.
gers_id: d5583490-c0ed-4f71-ac6e-131480519238
overture_version: 1
status: finished
lon: -75.51631311428571
lat: 39.24109178571428
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001377
anchor:
  lon: -75.51631311428571
  lat: 39.24109178571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006c9159620ae152c0e19dd733df9e4340a0fa07910ce152c0f3aca415df9e43402f87dd770ce152c0ef1582c1da9e4340e867ea750be152c0d2cec4cfda9e4340c5ed2b6a0be152c03253ffc5d89e4340d7a3703d0ae152c0d34ac6d6d89e43406c9159620ae152c0e19dd733df9e4340
  bbox:
  - -75.516392
  - 39.2409904
  - -75.51625
  - 39.2411866
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001377 — Laws, Alexander, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1563: 2.5-story gable-roofed braced-frame dwelling, frame wings to rear along Walnut St, aluminum siding, fine Eastlake porch, round-arched roof dormers, Greek Revival entry with 3-light transom/sidelights, side-hall plan, interior gable-end chimney, earliest 1-story kitchen wing with large gable/hearth/loft. Photos: 3-bay facade, full Eastlake porch, two round-arched dormers, shutters, side elevation with rear wings stepping down.

MATCH: TOP candidate chosen: named 'Alexander Laws House', score 51.6, dist 7.1 m, area 211.3 m2, L-shaped outline = main block + rear wings. Identity high.
Chosen: d5583490-c0ed-4f71-ac6e-131480519238 v1, score 51.6, dist 7.1 m, area 211.3 m2, Overture height None, name Alexander Laws House, sources ['OpenStreetMap'], evidence ['dist 7.1m', "name-sim 0.75 'Alexander Laws House'"]. NRHP point [-75.51621665299996, 39.24093359300008] (never the anchor).
Anchor = primary footprint ring vertex-mean (-75.51631311428571, 39.24109178571428), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands, cornices/chimneys/porches/dormers as documented.

Heights: eave 6.4 m, total 9.8 m. Eave 6.4/ridge 9.8 m from 2.5-story photo proportions; no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring. Footprint problem: L outline full-width to mid-depth; main/wing/kitchen splits and porch depth inferred from outline notches and photos.

## Stage 5 fix (judge HELD, largest discrepancy: blank shutterless long elevation, dormers not round-arched)

Dark shutters added flanking facade, east-gable, rear-wing and kitchen windows. Walnut St (east) rear-wing elevation filled: 3 shuttered upper bays, 2 shuttered ground windows, side door with hood. Dormers rebuilt round-arched: arched window with stepped barrel cap replacing gabled dormer roofs. Candidate 230,914 bytes / 1,542 triangles; render shows shuttered east elevation with wing door/hood and barrel dormer caps. `rounds/stage-5.gltf` byte-identical to candidate.

## Judge reviews

# Judge KJ14 — 83001377

Final scores: 3.5/3.0/3.0/3.5/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Long side/rear elevations are largely blank and shutterless versus the shuttered Walnut St elevation in Photo 3; dormers read as small gables, not round-arched.
footprintProblem: merged

Identity: high — named 'Alexander Laws House' footprint, L outline matches main block plus rear wings stepping down to 1-story kitchen wing. Massing/roof 3.5: 2.5-story gabled main, lower rear wing and kitchen wing with both chimneys are correct in sequence, though wing roofs are steep and overlap awkwardly. Openings/bays 3.0: 3-bay facade with side-hall door and east gable windows correct, but prominent side elevation lacks its shuttered windows. Features 3.0: full Eastlake porch, columns/rail/steps and two dormers present, but porch detail is generic, dormers are not round-arched, and no shutters. Materials/color 3.5: pale clapboard/aluminum siding and dark roof correct. Footprint fit 3.5: merged L outline rooted well; main/wing/kitchen splits inferred. Independent judge KJ14, did not sculpt; rendered candidate.gltf and compared with cache-K9 nomination text/photos (renderer ignores texture, shards openings).

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Wing roofs remain steep and overlap awkwardly at the main/wing junction, and Eastlake porch detail is generic.
footprintProblem: merged
Justification: Stage-5 fix verified (candidate.gltf byte-identical to rounds/stage-5.gltf) and addresses the largest discrepancy: dark shutters now flank facade, east-gable, rear-wing and kitchen windows; Walnut St rear-wing elevation has 3 shuttered upper bays, 2 shuttered ground windows and hooded side door matching Photo 3; dormers rebuilt with arched windows and stepped barrel caps instead of small gables. Massing/roof 3.5 (2.5-story gabled main, rear wing and 1-story kitchen stepping down, both chimneys), openings/bays 3.5 (regular shuttered rhythm, no regression), features 3.5 (full porch, columns/rail/steps, round-arched dormers), materials/color 3.5 (pale siding, dark roof/shutters), footprint fit 3.5 (merged L outline rooted, splits inferred). Identity high: named 'Alexander Laws House' footprint, L outline matches main plus rear wings.
