---
nrhp_ref: '80002187'
name: Peet, David N., Farmstead
state: minnesota
county: wilkin
city: Wolverton
address: CR 32
gers_id: b93b8eb8-7ff6-49c2-9b3c-f08b0cb82ee7
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.645571
lat: 46.61734133
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002187
sculpt: sculpt.py
anchor:
  lon: -96.645571
  lat: 46.61734133
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b4e386df4d2958c059fd1186014f47400e15e3fc4d2958c0c2172653054f4740899ae8f3512958c00fb56d18054f4740e2cb4411522958c055f99e91084f4740ffb0a547532958c0b401d880084f47404d4eed0c532958c005a3923a014f4740b4e386df4d2958c059fd1186014f4740
  bbox:
  - -96.645708
  - 46.617225
  - -96.645378
  - 46.617449
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002187 — Peet, David N., Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1902 frame Queen Anne farmhouse, irregular plan, octagonal corner tower with flared conical roof, first-floor bay, Palladian window in front gable, sunburst open gable over screened front porch, two stories, stone basement (photo: white clapboard, tall conical tower, gabled wings, bay windows). Barn/silo/windmill are separate structures.

## Match decision

Chosen GERS `b93b8eb8-7ff6-49c2-9b3c-f08b0cb82ee7` v4, score 90.0, dist 0.0 m,
area 380.1 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
Point-in GERS b93b8eb8 score90 area380m2; 571m2 northern rectangle is the barn (rejected), small eastern shed rejected. House footprint oversize/merged with porch/bays, modelled at house scale inside it.
Anchor = footprint ring vertex-mean (-96.64557100, 46.61734133), never the NRHP point [-96.64557728599999, 46.617327774000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.5×12.5 m block on footprint axes (u at 180°, front at +v, centre offset -2.14,0.48), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 6.8 m / total 10.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.92, 0.9, 0.84, 1], ROOF [0.18, 0.18, 0.2, 1],
texture clapboard. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — wilkin 80002187 Peet, David N., Farmstead

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text + NPS photo in cache-mn12; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 3.5/3/3.5/4/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint 380 m2 is roughly double the modelled house (15.5x12.5 m) and Palladian window is placed as an arch on the side, not the front gable
footprintProblem: too-big

Critique: Octagonal corner tower with conical roof and finial, gabled wings, first-floor bay, screened-porch form, chimney and white clapboard match text/photo well. Sunburst open gable over porch and stone basement detail are weak; barn/silo/windmill are separate structures correctly excluded. Regression/detail: windows regular, tower cone/flared silhouette approximate, no signage invented.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
