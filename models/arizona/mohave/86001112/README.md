---
nrhp_ref: '86001112'
name: Armour and Jacobson Building
state: arizona
county: mohave
city: Kingman
address: 426--430 Beale St.
gers_id: bd20d309-1214-4397-b643-efbc9dc56d74
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05174598
lat: 35.18933368
eave_height_m: 7.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001112
sculpt: sculpt.py
anchor:
  lon: -114.05174598
  lat: 35.18933368
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000787a4a7350835cc00a8fec003e9841405f1ed72b51835cc08d3ff61f3e984140d0ed258d51835cc0ba049612389841403df207034f835cc0ba7a5fa637984140cc50cbc54e835cc0a0127c783b984140cc22b9a14e835cc0f8f5e8b23d984140496f13494f835cc0bd676ecf3d984140724ae5924f835cc0e0e12cdb3d984140787a4a7350835cc00a8fec003e984140
  bbox:
  - -114.0518525
  - 35.1891983
  - -114.0516743
  - 35.1893959
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001112 — Armour and Jacobson Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1921 two-story 20th-century commercial, concrete/stucco, flat built-up roof, flat parapet with projecting cornice front, pilasters rising to cornice (4 square cornice elements), original plate-glass display windows, 1/1 double-hung discrete+paired 2nd floor, 2 recessed entry bays west + doors east bay, wood-frame storefront clerestory over front. Form+photos read/viewed (historic photo shows long 2-story block).

## Match decision

Chosen GERS `bd20d309-1214-4397-b643-efbc9dc56d74` v1, score 38.2, dist 1.8 m,
area 290.8 m², sources OpenStreetMap.
Top candidate b31730e5 is named W.A. Gruninger Building and point-in for 86001141, explicitly rejected. Chosen bd20d309 290.8m2 score38.2 dist1.8m (nearest defensible, adjacent east).
Anchor = footprint ring vertex-mean (-114.05174598, 35.18933368), never the NRHP point
(-114.05174769499996, 35.18918625500004). Identity confidence: defensible (point-in/name/score).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.5×14.2 m block on footprint axes (u at 84.1°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): storefront grounded on a bulkhead with plate glass, clerestory reframed as mullioned wood-frame band (not floating), recessed entry bays with doors, discrete/paired 1/1 rhythm, square cornice elements. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 7.2 m / total 7.9 m from form stories + photo proportion.
Palette wall [0.8, 0.76, 0.68, 1] / roof [0.5, 0.48, 0.46, 1] / accent [0.35, 0.3, 0.26, 1], texture stucco, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001112 Armour and Jacobson Building (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: plate-glass storefront and wood-frame clerestory read as a floating band
footprintProblem: none

## Critique
Flat parapet, projecting cornice, pilasters to cornice and two-story commercial massing are right, and rejecting the named Gruninger footprint was correct. Recessed entry bays, discrete/paired 1/1 rhythm and concrete/stucco distinction need strengthening; clerestory geometry looks like scaffolding in render.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: side elevation remains largely blank and concrete/stucco distinction is plain; clerestory still reads as a band
footprintProblem: none

### Critique
Storefront grounded on a bulkhead with plate glass, clerestory reframed as a mullioned wood-frame band, recessed entry bays and discrete/paired 1/1 rhythm improve the two-story commercial front; flat parapet, projecting cornice and pilasters were already right and rejecting the named Gruninger footprint was correct. Visible side wall and materials keep it just below the bar.

### Regression / detail check
Vs stage-3: front openings more regular/grounded, no overlapping-window regression. Cornice/pilaster silhouette checked; no signage lettering, acceptable at scale.
