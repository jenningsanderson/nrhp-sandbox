---
nrhp_ref: 86001231
name: Chester Congregational Church
state: new-hampshire
county: rockingham
city: Chester
address: 4 Chester St.
gers_id: ade530cd-9c4c-489b-a925-d856e1481669
overture_version: 3
status: finished
lon: -71.2568969
lat: 42.95766725
eave_height_m: 7
total_height_m: 17
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001231.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001231.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001231
sculpt: sculpt.py
anchor:
  lon: -71.2568969
  lat: 42.95766725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007270e99873d051c038482d39937a454037a6272c71d051c074c872b7907a45405c887a666ed051c00ceb2175967a454097523cd370d051c0d06adcf6987a45407270e99873d051c038482d39937a4540
  bbox:
  - -71.2570555
  - 42.9575414
  - -71.2567383
  - 42.9577931
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001231 — Chester Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
Identity: confident exact-name.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Greek Revival rectangular wooden church 40x75ft granite rubble foundation gable asphalt roof, SW gable facade temple front 3 bays 4 flush piers recessed panels, central paired 6-panel doors, flanking paired 1/1 windows, 3 gallery windows above, architrave/cornice pediment triangular louvered fan, side elevations 3 high paired 6/6 windows louvered blinds, rear organ shed arched windows +12/12 attic, 3-stage tower SW ridge: square clock stage, belfry corner piers pediments louvered panels, diagonal 4-sided spire weathervane. Photo front/east viewed.

## Match decision

Chosen ade530cd score82.8 dist4.1m name 'Chester Congregational & Baptist Church' 345.8m2 (40x75ft=279m2 + tower/foundation); rejected aff54958 Vestry NW. Confident.
Anchor = footprint ring vertex-mean (-71.2568969, 42.95766725), never the NRHP point (-71.25688654799995, 42.95783048800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 54.6deg, 23x13m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/dormers as documented; lettering not modelled.

Heights eave 7 m / total 17 m from nomination form and
photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 86001231 Chester Congregational Church
Judge agent: b9dd215c-4307-4040-a905-e8d665c42193
Scores: M/O/F/Mat/FP = 3/4/3/4/4 = 3.60
Final scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Spire is a squat 4 m-wide pyramid on a tower protruding in front of the facade; narrow and heighten the diagonal spire, set the tower back on the ridge, and add belfry piers/louvers on all faces.
footprintProblem: too-big

Greek Revival temple front reads well: 3 bays, 4 piers, paired center doors, flanking windows, 3 gallery windows, cornice band.
Side elevations have the 3 high paired windows; rear organ shed and attic window present, though shed arched windows and blinds are missing.
Clock disc and belfry opening appear only on the front; triangular louvered pediment fan absent.
Footprint 23.9x14.7 m exceeds the stated 40x75 ft and tower/organ shed project beyond it, hence too-big.
Identity confident: exact-name footprint at 4.1 m.
