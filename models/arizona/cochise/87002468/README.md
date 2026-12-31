---
nrhp_ref: '87002468'
name: Monte Vista Lookout Cabin
state: arizona
county: cochise
city: Elfrida
address: Monte Vista Peak
gers_id: cbf83fec-774a-4327-8bc2-454fdeac9570
overture_version: 1
status: held
held_reason: 'identity_held: cabin vs tower reassignment, named cabin chosen over
  lookout tower'
lon: -109.31503143
lat: 31.8249973
eave_height_m: 2.9
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002468.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002468.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002468
sculpt: sculpt.py
anchor:
  lon: -109.31503143
  lat: 31.8249973
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000686b8ebd28545bc0648ff57931d33f40d3abb7bc28545bc0bb86cf8c34d33f40a90fc9352a545bc03804d89134d33f40736f34362a545bc0e10cfe7e31d33f40686b8ebd28545bc0648ff57931d33f40
  bbox:
  - -109.3150764
  - 31.8249737
  - -109.3149864
  - 31.8250209
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity_held: cabin vs tower reassignment, named cabin chosen over
    lookout tower'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002468 — Monte Vista Lookout Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

Monte Vista Lookout Cabin (photo viewed; Text not digitized): 1-story horizontal log cabin, steep gable roof extending over front porch on log posts, small windows, lookout tower separate behind (not modelled).

## Match decision

Chosen GERS `cbf83fec-774a-4327-8bc2-454fdeac9570` v1, score 44.8, dist 30.4 m,
area 44.1 m², sources OpenStreetMap, name Monte Vista Cabin.
REJECTED top-scored 'Monte Vista Peak Lookout' 34.8m2 height 12m = tower structure; chose named 'Monte Vista Cabin' 44.1m2 at 30.4m, score 44.8. Identity: identity_held: cabin vs tower reassignment.
Anchor = footprint ring vertex-mean (-109.31503143, 31.82499730), never the NRHP point
([-109.31532556199994, 31.825195136000048]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 5.2×8.5 m block on footprint axes
   (u at 89.8°, front at +v), roof form per evidence (gable_u).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.42, 0.3, 0.2, 1], roof [0.38, 0.34, 0.3, 1], accent [0.25, 0.22, 0.2, 1],
   texture log.
5. Fix round (stage-5, = candidate): separate porch shed slab removed; one steep gable now extends over the front porch on three log posts with log beam; smaller regular cabin windows. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 2.9 m / total 5.2 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 87002468 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: front porch roof reads as a detached/misaligned slab rather than the steep gable extending over the porch on log posts
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Horizontal log walls, steep gable and named cabin footprint (correctly rejecting the 12 m tower) are right. Porch structure and small-window rhythm are weak in render; log colour relies on texture/palette rather than render base colour. Tower correctly omitted.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Openings regular but sparse; porch silhouette is the defect, no invented signage.

## Re-judge (stage-5, independent)

Final scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: log texture/colour still palette-dependent in render; porch posts read thin at this scale
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: Separate porch slab removed: one steep gable now extends over front porch on log posts/beam as in photo, horizontal log walls, smaller regular cabin windows, named Monte Vista Cabin footprint with 12 m tower correctly rejected/omitted. Meets pass bar.

Regression/detail check: vs stage-3: porch silhouette corrected, windows smaller and regular, tower not modelled, no invented signage/chimney. No regression.
