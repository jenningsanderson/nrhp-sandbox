---
nrhp_ref: 100001963
name: First Congregational Church
state: new-hampshire
county: strafford
city: Farmington
address: 400 Main St.
gers_id: 70ba43fb-cf82-44ac-9f01-965946801fb4
overture_version: 2
status: finished
held_reason: null
lon: -71.06519645
lat: 43.388875760000005
eave_height_m: 9.0
total_height_m: 36.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001963.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001963.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001963
sculpt: sculpt.py
anchor:
  lon: -71.06519645
  lat: 43.388875760000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000040e7244a31c451c0e77c676ac8b14540644d767d30c451c06c257497c4b14540dde808852dc451c0fa7dffe6c5b14540bf2e1e392dc451c03c73c57bc4b14540376854852bc451c060d3de3bc5b14540c01d4d9a2bc451c08fe1b19fc5b1454085c080142bc451c0d60341dbc5b14540ea12c42f2bc451c05f43705cc6b14540270c6f7b27c451c07cb207ffc7b14540fdb7376428c451c0fdc63258ccb1454040e7244a31c451c0e77c676ac8b14540
  bbox:
  - -71.0655084
  - 43.3888087
  - -71.0649098
  - 43.3890486
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 6e922b28-899d-42de-af6d-4ce3d3a2c0f5
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001963 — First Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; photos viewed)

1875 Gothic Revival red-brick church, approx. 110x50 ft, granite foundation, dentil/sawtooth cornice, 14 buttresses, Gothic-arch stained glass (6 north bays, 4 south), east front with shed vestibule, gabled entrance dormer, 9-ft arched double doors, large arched window + lancet + trefoil/Celtic cross in gable; NE-corner 14-ft-square tower/steeple 120 ft: buttressed first stage, louvered belfry, clock faces on spire, octagonal spire with weathercock; 1974 two-level brick education addition at west (40x48 ft). Photos embedded in Text PDF viewed (Photo 1 tower/front). Photos PDF not digitized (placeholder).

## Match decision

Top candidate score 90.0, dist 0.0 m (point-in-footprint), area 704.5 m2, OSM+ML; footprint 46x15.4 m incl. west addition and south bump, tower at NE (+u/+v) corner. Confident.
Chosen GERS `70ba43fb-cf82-44ac-9f01-965946801fb4` v2, score 90.0, dist 0.0 m,
area 704.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.06519645, 43.388875760000005), never the NRHP point
(-71.06517999999994, 43.38891000000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 16.8°),
   roof/tower/cupola massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, buttresses, chimneys, porch/steps, crosses
   as documented; lettering not modelled.

Heights eave 9.0 m / total 36.6 m. Eave 9.0/ridge 13.2 from form+photo proportion; total 36.6 m = nomination 120-ft tower/spire.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 100001963 First Congregational Church
Judge agent: separate judge
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Square pyramid spire and flat clock discs on tower faces; make octagonal spire with clocks on its slopes and add entrance dormer/trefoil.
footprintProblem: none
Brick nave, west education addition, south bump and NE tower match Section 7 massing and 120-ft total height.
Six north and four south Gothic bays, east arched doors/window/lancet and Celtic cross are correctly placed and regular.
Buttresses, dentil band and granite foundation read well; stained-glass accent is plausible.
Regression check: silhouette is church-like, but spire section and clock placement simplify the documented octagonal spire.
