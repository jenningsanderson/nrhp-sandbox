---
nrhp_ref: '05000422'
name: Strawberry School
state: arizona
county: gila
city: Strawberry
address: 9318 Fossil Creek Rd., approx. 1.5 mi. W of AZ 87/260
gers_id: 4f4b51f6-66b5-4299-99d9-e764ad8cfaa3
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned: named schoolhouse 38.6m, nearer unnamed
  rejected'
lon: -111.5193684
lat: 34.40598595
eave_height_m: 2.9
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000422
sculpt: sculpt.py
anchor:
  lon: -111.5193684
  lat: 34.40598595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cf5f329f3de15bc033124658f933414063ee5a423ee15bc088c0ecf9f5334140e7e9b70a3de15bc07dd0b359f5334140525b8f673ce15bc027220db8f8334140cf5f329f3de15bc033124658f9334140
  bbox:
  - -111.519425
  - 34.405925
  - -111.5193118
  - 34.4060469
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity reassigned: named schoolhouse 38.6m, nearer
    unnamed rejected'
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000422 — Strawberry School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

1885 one-room log schoolhouse 30x20 ft, sandstone foundation, medium-pitch gable shake roof, double-hung windows, single door, iron bell in frame cradle at gable end above entry (no tower), later 8x24 ft front porch with rustic pole railing. Photos viewed.

## Match decision

Chosen GERS `4f4b51f6-66b5-4299-99d9-e764ad8cfaa3` v2, score 23.2, dist 38.6 m,
area 85.1 m², name Strawberry Schoolhouse, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Rejected nearer unnamed footprints; named 'Strawberry Schoolhouse' 38.6m, area 85.1m2 matches 30x20ft+porch.
Anchor = footprint ring vertex-mean (-111.5193684, 34.40598595), never the NRHP point [-111.51947601699999, 34.40638764300007].
Identity flag: identity_held: name+size reassignment.

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.1×11.9 m block on footprint axes (u at 162.5°, front at +v), gable_v roof.
2. Openings/features: 1 floor(s), 2 front bays, 3 side bays, rect openings per Section 7/photos.
3. Refinement: porch, bell, chimney, steps as documented; lettering not modelled.

Heights eave 2.9 m / total 4.6 m from nomination form and photo proportion.
Palette wall [0.5, 0.38, 0.26, 1], roof [0.45, 0.36, 0.28, 1], texture log. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Single centre door (second front/back doors removed), oversized masonry chimney replaced by small stovepipe, walls darkened to dark horizontal log with log-course bands; bell-in-frame and rustic porch railing retained. Regression: gable/porch/bell unchanged in form, side windows regular.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 05000422 Strawberry School

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Two front doors and an oversized masonry chimney contradict single-door log schoolhouse with small stovepipe; pale walls understate dark horizontal log construction.
footprintProblem: none

## Critique
- Massing/roof 4/5, openings/bays 3/5, features 3/5, materials/color 3/5, footprint fit 4/5.
- Two front doors and an oversized masonry chimney contradict single-door log schoolhouse with small stovepipe; pale walls understate dark horizontal log construction.

## Regression / detail check
Gable form, front porch and bell-in-frame are present and correctly not a tower; side windows regular. Chimney scale is the main silhouette regression. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 2/3/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Stage-5 regression: a giant dark blob geometry engulfs the rear roof, contradicting the small stovepipe and dark horizontal log schoolhouse despite the single door and log bands.
footprintProblem: none
Regression check FAILED vs stage-3: oversized chimney/second doors removed, but new dark mass is a major silhouette error; bell/porch/gable otherwise retained.
