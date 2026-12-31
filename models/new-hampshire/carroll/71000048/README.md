---
nrhp_ref: 71000048
name: Joy Farm
state: new-hampshire
county: carroll
city: Silver Lake
address: Salter Hill Rd.
gers_id: d7198957-278f-4a33-b83c-e363dbd60f03
overture_version: 1
status: held
lon: -71.18490291666667
lat: 43.91631258333334
eave_height_m: 3.45
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000048.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000048.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000048
sculpt: sculpt.py
anchor:
  lon: -71.18490291666667
  lat: 43.91631258333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003ff0e7cad6cb51c060bcd52945f545402e60b829d4cb51c0a7de646545f54540bd5fbb6ad4cb51c068aed3484bf54540cf6bec12d5cb51c0f135ba394bf545406f63b323d5cb51c0b573f5be4cf54540a487461cd7cb51c0500aa9914cf545403ff0e7cad6cb51c060bcd52945f54540
  bbox:
  - -71.1850043
  - 43.9161732
  - -71.1848244
  - 43.9164046
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; held (carroll-1): identity accepted (named E. E. Cummings House,
  polygon-overlap); east dormers read weakly/sink into steep roof, block remains long
  (JUDGE)'
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; held (carroll-1): identity accepted (named E. E. Cummings
    House, polygon-overlap); east dormers read weakly/sink into steep roof, block
    remains long (JUDGE)'
  sculptor_agent: e58e7eb5-c6f3-45f1-8f5e-e5ef7f3d3dd2
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000048 — Joy Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, HELD fix round).
Status held: confident (name convergence); awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story white clapboard main house, 2 interior chimneys, modified gable roof flattened at ridge to railed deck; east front 4 bays each gabled dormer, northern bay recessed as wing, center door under flat-roof porch on 2 square posts, dormer door to balcony, stair to deck; north screen porch, south 2+4 windows, west gentler roof slope, projecting 2nd floor, full screen porch. Barn north and octagonal shingled tower east are separate contributing structures, not modelled in main footprint. Photos: east front with dormers/deck/barn, tower.

## Match decision

Chosen d7198957 v1 score30.0 dist148.5m area307.3 named 'E. E. Cummings House' with polygon-overlap 1.00; NRHP point is farm-complex centroid far north, so distance is not identity evidence. Rejected c5dc8fed 254.4m2 rectangle north of house as barn (text/photo: barn near north end). Name+polygon convergence = confident despite score<34.
Anchor = footprint ring vertex-mean (-71.18490291666667, 43.91631258333334), never the NRHP point
(-71.18447153416078, 43.917714417725925). Identity: confident (name convergence).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -90°, U -10.02..15.26, V -7.98..6.1499999999999995), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   and material palette per evidence. Eave 3.2 m, total 6.2 m
   (tower/cupola may exceed total where noted in sculpt.py).
5. Stage-5 fix (judge HELD 3.20, largest discrepancy: missing screen porches/projecting floor, overlong block): main block shortened 22.3->19.3m and ridge raised to 6.8m with gentler west roof slope; west full screen porch (shed roof, regular columns, screen panels with open gaps) and north screen porch added; projecting second floor (jetty with brackets and regular upper sash) over the west porch; windows moved onto actual wall planes. Barn/octagonal tower remain separate structures, not modelled.

6. Stage-6 fix (re-judge HELD 3.40, largest discrepancy: east 4-dormer/balcony front reads weakly, block long/low): eave raised 3.2->3.45m and ridge 6.8->7.2m (chimneys accordingly); 4 east dormers enlarged (1.9x2.0m) and projected to the eave line with trim sills (were recessed behind eave); ground-floor east sash aligned under dormers with center-door bay kept (4 bays total); balcony widened with side rails and brackets; east cornerboards + eave fascia. Ridge deck/rails, screen porches, jetty unchanged; no window-regularity regression.

## Judge reviews

# Judge review — 71000048 Joy Farm
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Add north/west screen porches and projecting second floor; shorten overlong main block
footprintProblem: none
Flattened ridge deck with rails, 4 gabled dormers, balcony porch and 2 chimneys capture Joy Farm's distinctive east front in photo.
Block reads overlong/low; screen porches and gentler west slope/projecting floor are missing.
Barn and octagonal tower correctly omitted as separate structures; name/polygon identity accepted.

## Re-judge after stage 5
Re-judge scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: East 4-dormer/balcony front reads weakly; block still long and low in render
footprintProblem: none
North and west screen porches, projecting second floor with brackets, gentler west slope and shortened/raised main block address the stage-3 discrepancy; 4 east dormers remain in sculpt.py.
Ridge deck, chimneys and regular sash kept, no window-regularity regression. Improvement +0.20 over prior 3.20, below pass bar.

## Re-judge after stage 6
Re-judge scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: East dormers still read weakly in render — only one full dormer face, others sink into the steep roof slope; block remains long
footprintProblem: none
Raised eave/ridge, aligned ground sash under dormers, widened balcony with side rails/brackets, cornerboards/fascia; ridge deck, screen porches and jetty retained.
Regression check vs stage 3: sash regularity kept and silhouette features are documented, but dormer legibility is no better than stage 3 despite enlargement. No mean change from stage-5 3.40, below pass bar.
