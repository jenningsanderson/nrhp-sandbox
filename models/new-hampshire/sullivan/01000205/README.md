---
nrhp_ref: 262277
name: Blow-Me-Down Grange
state: new-hampshire
county: sullivan
city: Plainfield
address: 1071 NH 12-A
gers_id: dbcd3e27-b6d5-422a-b4ea-20ad4e73343d
overture_version: 4
status: finished
lon: -72.3562416
lat: 43.533836475
eave_height_m: 5.4
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000205.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000205.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000205
sculpt: sculpt.py
anchor:
  lon: -72.3562416
  lat: 43.533836475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008576f3f9cd1652c0097bc9b557c445407eca8c12cf1652c0f3e8465854c445403f462f59cb1652c0a1aea4cb51c4454045f29540ca1652c04b00fe2955c445408576f3f9cd1652c0097bc9b557c44540
  bbox:
  - -72.3563887
  - 43.5337462
  - -72.3560945
  - 43.5339267
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: e2686e57-32b9-41d4-82fd-975bd65b3f4f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000205 — Blow-Me-Down Grange

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence
1839 Greek Revival brick gable-front hall 40x54ft on granite foundation, wood gable walls, standing-seam metal roof, two-stage square wooden tower at west front, two central front doorways with 6/6 window above each, end bays bricked-in behind louvered blinds, flushed-board tympanum with tablet. Photo: west+south facades, tall shuttered side windows.

## Match decision
confident score35.5 dist4.5m area254m2 (ML outline 20.4x12.6m vs nomination 16.5x12.2m, length oversize); second candidate 168m2 at 20.9m rejected as smaller/nearer road fragment. Chosen GERS `dbcd3e27-b6d5-422a-b4ea-20ad4e73343d` v4, score 35.5, dist 4.5 m, area 254.0 m2, sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.3562416, 43.533836475), never the NRHP point (-72.35607433399997, 43.53378412600006).

## Model / stages / heights
1. Massing: footprint-rooted block(s)/roof/tower per evidence (frame u at -24.9 deg).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower caps as documented; lettering not modelled.
Heights eave 5.4 m / total 13.2 m from nomination form and photo proportion. Unseen elevations follow documented rhythm. Mapillary not used.
5. Fix (stage-5, judge HELD 3.40): main block shortened 18.0→16.5m (54ft nomination) inside oversize ML outline; front end bays bricked-in with louvered blinds instead of glazing; shutters added to tall side windows; side bay rhythm kept regular.

## Judge reviews

# Judge review — 01000205 Blow-Me-Down Grange
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Shorten main block from 18.0 m to the nominated 16.5 m (54 ft) and brick-in/louver the front end bays instead of glazing them.
footprintProblem: too-big

Gable-front brick hall, two-stage west tower, paired central doors with windows above and tablet all read correctly against Section 7 and photo.
Model length follows the oversize ML outline (20.4 m class) rather than the 40x54 ft nomination, stretching side bay rhythm.
Front end bays are open sash; nomination says bricked-in behind louvered blinds. Tower belfry arches and pyramid cap are plausible but simplified.
Brick/red wall, metal-grey roof and granite-tone foundation band are right; shutters on tall side windows are missing.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Tower belfry remains solid/simplified vs open two-stage tower in photo; tablet/signage only suggested.
footprintProblem: too-big
Stage-5 fix verified in code/render: block shortened to 16.5 m (54 ft), front end bays bricked-in with louver slats, regular shuttered tall side windows added.
No regression vs stage 3; bay rhythm stays regular and silhouette (gable front, west tower, pyramid cap) matches photo.
Improvement from prior mean 3.40; oversize ML outline still caps footprint fit at 3.
