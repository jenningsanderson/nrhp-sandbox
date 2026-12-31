---
nrhp_ref: 13000009
name: Smith Chapel
state: new-hampshire
county: strafford
city: Durham
address: 45 Mill Pond Rd.
gers_id: f8e36ee4-c869-4705-887a-d5d70fc21768
overture_version: 1
status: finished
held_reason: null
lon: -70.9237718
lat: 43.129793449999994
eave_height_m: 3.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000009
sculpt: sculpt.py
anchor:
  lon: -70.9237718
  lat: 43.129793449999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003e810b0d1fbb51c0bacd65b49f9045409cb11ead20bb51c09879bcda9b9045408b7a771a1fbb51c06f2e59709a9045402c4a647a1dbb51c09182024a9e9045403e810b0d1fbb51c0bacd65b49f904540
  bbox:
  - -70.9238694
  - 43.1297131
  - -70.9236742
  - 43.1298738
publishable: true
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
  sculptor_agent: 6e922b28-899d-42de-af6d-4ce3d3a2c0f5
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000009 — Smith Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; photos viewed)

1900 Late Gothic Revival memorial chapel, ashlar granite, rectangular approx. 17.5x27.5 ft per nomination, steep slate gable roof, low parapets with smooth granite caps, Celtic/Ionic cross on front (NE) gable, diagonal corner buttresses + mid-side buttresses, double-lancet stained glass on long elevations (2 bays), larger Gothic windows on gable ends, 6-ft-3 double-leaf front doors under Gothic tracery window, stone flue chimney at rear. Photos embedded in Text PDF (interior viewed); Photos PDF not digitized.

## Match decision

Top candidate score 37.5, dist 2.5 m, area 138.5 m2, OSM; 15.4x9.2 m rectangle at chapel site, long axis NE. Identity confident, BUT footprint is ~1.8x nomination plan dimensions (5.3x8.4 m) - modelled rooted in footprint per brief, size discrepancy flagged identity_held for judge.
Chosen GERS `f8e36ee4-c869-4705-887a-d5d70fc21768` v1, score 37.5, dist 2.5 m,
area 138.5 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-70.9237718, 43.129793449999994), never the NRHP point
(-70.92383053299994, 43.12971212900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 58.2°),
   roof/tower/cupola massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, buttresses, chimneys, porch/steps, crosses
   as documented; lettering not modelled.

5. Fix round (judge HELD 3.40, footprint too-big): remodelled at nomination size 27.5x17.5 ft (8.4x5.3 m) centred inside the oversize 15.4x9.2 m footprint; eave/ridge/window scale reduced (eave 3.4, ridge 6.4, cross 7.0), parapets with granite caps added, regular double-lancet bays kept. Oversize footprint/anchor unchanged and still flagged.

Heights eave 3.4 m / total 7.0 m (stage 5 nomination-size: ridge 6.4, cross 7.0).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 13000009 Smith Chapel
Judge agent: separate judge
Final scores: 3/4/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Footprint/model 15.4x9.2 m vs nomination 8.4x5.3 m; re-match or shrink to nomination plan before shipping as rooted model.
footprintProblem: too-big
Granite ashlar, steep slate gable, double-lancet side bays, gable tracery/altar windows and cross match evidence.
Corner/mid-side buttresses and rear stone flue are present; openings are regular, not over-complicated.
Identity at chapel site is plausible, but plan is about 1.8x nomination dimensions in each axis.
That oversize footprint inflates eave/ridge and window scale, so footprint fit fails despite good detailing.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Low parapets were added along both eaves, but nomination places front/rear parapets at the gable ends; move them there and remove the eave parapets.
footprintProblem: too-big
Nomination-size 8.4x5.3 m plan centred in the oversize footprint fixes the stage-3 scale inflation; regular double-lancet bays, buttresses, flue and gable cross remain evidence-based with no window regression.
Footprint outline is still ~1.8x the nomination plan, so fit is only 3 despite confident identity/site.
Improvement vs prior 3.40, despite the misplaced-parapet silhouette detail.
