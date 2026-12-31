---
nrhp_ref: '87002493'
name: Diamond Point Lookout Cabin
state: arizona
county: gila
city: Tonto Village
address: Tonto National Forest
gers_id: 86008617-eacb-4be7-a957-2475a95f9c76
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive only candidate; text not digitized
lon: -111.1928105
lat: 34.28765325
eave_height_m: 2.8
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002493.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002493.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002493
sculpt: sculpt.py
anchor:
  lon: -111.1928105
  lat: 34.28765325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005760c8ea56cc5bc077d66ebbd024414092921e8656cc5bc0dc679599d22441405089eb1857cc5bc0ff3d78edd22441401557957d57cc5bc0cb30ee06d12441405760c8ea56cc5bc077d66ebbd0244140
  bbox:
  - -111.19284
  - 34.28762
  - -111.192781
  - 34.287687
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 1.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive only candidate; text not digitized
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002493 — Diamond Point Lookout Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

Small wood lookout cabin beside steel fire tower: steep gable roof, vertical/board siding, single front window and door, small chimney/stovepipe. Text PDF not digitized; photos viewed (cabin right of tower).

## Match decision

Chosen GERS `86008617-eacb-4be7-a957-2475a95f9c76` v1, score 25.0, dist 15.0 m,
area 22.8 m², name None, sources ['OpenStreetMap'].
Only candidate, dist 15.0m, area 22.8m2 cabin-sized; assumptive nearest.
Anchor = footprint ring vertex-mean (-111.1928105, 34.28765325), never the NRHP point [-111.19278344299994, 34.287485530000026].
Identity flag: identity_held: assumptive; text not digitized.

## Model / stages / palette / heights

1. Massing: footprint-rooted 3.4×6.8 m block on footprint axes (u at 161.0°, front at +v), gable_v roof.
2. Openings/features: 1 floor(s), 2 front bays, 2 side bays, rect openings per Section 7/photos.
3. Refinement: chimney, steps as documented; lettering not modelled.

Heights eave 2.8 m / total 4.4 m from nomination form and photo proportion.
Palette wall [0.5, 0.42, 0.32, 1], roof [0.42, 0.38, 0.34, 1], texture wood. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Single front door and single front window; second door, back door and formal steps removed (one low step); oversized masonry chimney replaced by small stovepipe; one side window each side. Regression: steep gable/wood palette retained, no tower (separate structure).
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 87002493 Diamond Point Lookout Cabin

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/2/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Oversized masonry chimney, two front doors and formal steps contradict small cabin with single window/door and small stovepipe (text not digitized, photos primary).
footprintProblem: none

## Critique
- Massing/roof 4/5, openings/bays 2/5, features 2/5, materials/color 3/5, footprint fit 4/5.
- Oversized masonry chimney, two front doors and formal steps contradict small cabin with single window/door and small stovepipe (text not digitized, photos primary).

## Regression / detail check
Steep gable and wood palette correct; no tower modelled (correct, tower is separate structure). Chimney/steps are invented silhouette details. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 2/3/1/3/4 = 2.60
Verdict: HELD
Largest discrepancy: Stage-5 regression: a giant dark octagonal blob engulfs the small cabin, overwhelming the single door/window and small stovepipe (photos primary, text not digitized).
footprintProblem: none
Regression check FAILED vs stage-3: second/back doors, formal steps and masonry chimney removed, but new dark mass is a major silhouette error; no tower modelled.
