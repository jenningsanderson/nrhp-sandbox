---
nrhp_ref: '73001151'
name: Spiegelberg House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 237 E. Palace St.
gers_id: 314e32fb-f466-4f20-b482-28c6d1e6b98f
overture_version: 2
status: finished
held_reason: null
lon: -105.9340522
lat: 35.686938579999996
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001151.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001151.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001151
sculpt: sculpt.py
anchor:
  lon: -105.9340522
  lat: 35.686938579999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000bec172dfc57b5ac09061bab5f1d741403b675595c77b5ac0018d2d5ff2d74140db44775ac87b5ac09eab521fedd7414052a3eb1dc97b5ac0f205d26aedd74140b1074955c97b5ac07bc102f3ebd741403aa9d491c87b5ac0286783a7ebd741404626e0d7c87b5ac02f1686c8e9d74140d65f6523c67b5ac0b95bedbce8d741406cddbc27c57b5ac0fdc1c073efd74140ca3e7e25c67b5ac00251e6d5efd74140bec172dfc57b5ac09061bab5f1d74140
  bbox:
  - -105.9341634
  - 35.6867901
  - -105.9339084
  - 35.6870841
publishable: true
footprint_problem: none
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
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001151 — Spiegelberg House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1880 two-story adobe house, ten rooms first floor/four second, Territorial exterior doors/windows, carpenter woodwork; photos show pitched shingle roofs with cross gables, front dormer, full-width front porch on piers with parapet detail, front bay window, chimneys - not flat-roof adobe form. Photos 1,3 viewed (front of house).

Nomination availability: Text digitized and read (description); Photos digitized and viewed. Mapillary not used.

## Match decision

Chosen GERS `314e32fb-f466-4f20-b482-28c6d1e6b98f` v2, score 90.0, dist 0.0 m,
area 452 m², sources OpenStreetMap, Microsoft ML Buildings.
Chosen top GERS, score 90.0 point-in-footprint, named 'Peyton Wright Gallery' (current use), 452m2. No reassignment.
Anchor = footprint ring vertex-mean (-105.9340522, 35.686938579999996), never the NRHP point
(-105.93398086799999, 35.68689690100007).

## Model / stages / palette / heights

1. Massing: Two cross-gabled two-story volumes. Envelope 19.8×27.9 m at 180° in footprint frame, centre offset (-1.5,0.2) from anchor.
2. Openings/features: Territorial windows both floors.
3. Refinement: Front porch, dormer, bay window, chimneys.

Heights eave 4.6 m / total 7.6 m: Two-story plus pitched roof from nomination/photos; Overture height 4.27m is eave-scale.
Gaps/inference: Cross-gable plan simplified to two gabled volumes; porch piers simplified to posts; former west portal absent per nomination.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Chaotic intersecting cross-gable slabs replaced: main gable kept, east volume clean hip roof; full-width front porch on piers with parapet rail, bay window cap/glazing, paired dormers, regular second-floor windows (were absent). Pitched shingle roof kept (not flat adobe).
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 73001151 Spiegelberg House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`73001151-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3.5/3/3.5/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Cross-gable roof is chaotic intersecting slabs; bay window/dormer/porch are token
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Pitched shingle cross-gables (correctly not flat adobe), front porch, dormer and chimneys are present on a point-in 452 m2 footprint. Roof planes intersect messily, two-story Territorial openings are sparse, and the full-width porch on piers with parapet detail and front bay do not read cleanly.

## Re-judge (stage 5)
Candidate == stage-5; render vs contact photos. Chaotic cross-gables replaced by main gable + clean hip, full-width porch on piers, bay, paired dormers and second-floor windows now read (az305/125); pitched shingle roof retained.
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Roof mass still oversized/dark relative to walls
footprintProblem: none
