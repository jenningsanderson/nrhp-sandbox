---
nrhp_ref: '86001118'
name: Carr, Raymond, House
state: arizona
county: mohave
city: Kingman
address: 620 E. Oak St.
gers_id: 470b82e0-cea9-4ebe-bf4e-41120c080145
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.04802292
lat: 35.18962487
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001118
sculpt: sculpt.py
anchor:
  lon: -114.04802292
  lat: 35.18962487
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b583b64112835cc0be761f364798414008ef062c14835cc08ed8ddf2479841401f0027ca14835cc019fca2a94398414044b467e011835cc0ae4be8894298414050340f6011835cc05fd0420246984140a374e95f12835cc0fa1e3f6546984140b583b64112835cc0be761f3647984140
  bbox:
  - -114.0481439
  - 35.1895306
  - -114.0479355
  - 35.1896957
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 86001118 — Carr, Raymond, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1916 Neo-Colonial Revival adobe house 40x45ft 2 stories, stucco, native-stone foundation/lower wall, medium gable asphalt shingles boxed bracketed broad eaves, multi-light discrete windows, central entry in offset porch with balcony above on 3 square cut-stone columns, 2nd-story French doors. Form+photo (sheet) read.

## Match decision

Chosen GERS `470b82e0-cea9-4ebe-bf4e-41120c080145` v4, score 33.8, dist 6.2 m,
area 230.9 m², sources Microsoft ML Buildings.
Ambiguous pair: chosen 230.9m2 dist6.2m NW of point (Kingman point-offset pattern) + near-square 16.7x14.9m vs form 40x45ft; rival 185.8m2 dist6.6m east is long 19x9.8m. Scores 33.8/33.4, identity_held.
Anchor = footprint ring vertex-mean (-114.04802292, 35.18962487), never the NRHP point
(-114.04789208399995, 35.189542870000025). Identity confidence: held/assumptive — flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.7×14.9 m block on footprint axes (u at -13.2°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): stone lower wall, cut-stone porch columns, balcony, French doors and bracketed eaves strengthened; ambiguous footprint pair identity remains held. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 6.8 m / total 9.2 m from form stories + photo proportion.
Palette wall [0.84, 0.8, 0.72, 1] / roof [0.46, 0.43, 0.4, 1] / accent [0.36, 0.3, 0.25, 1], texture stucco, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001118 Carr, Raymond, House (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: ambiguous footprint pair (33.8 vs 33.4) leaves identity held despite good model
footprintProblem: none

## Critique
Two-story gable massing, stone lower wall, offset porch with balcony on three cut-stone columns and French doors match form/photo well. Chosen near-square footprint fits 40x45 ft better than long rival, but margin is negligible — identity, not geometry, is the hold reason.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: ambiguous footprint pair (33.8 vs 33.4) leaves identity held despite a good model
footprintProblem: none

### Critique
Stone lower wall, cut-stone porch columns, balcony, French doors and bracketed eaves are strengthened; two-story gable massing and offset porch match the form. Chosen near-square footprint fits 40x45 ft better than the long rival, but the negligible margin means identity, not geometry, is the hold reason and the mean stays below the bar.

### Regression / detail check
Vs stage-3: features improve, windows regular; stone banding is stripe-like but documented. Porch/balcony/eave silhouette checked, no unevidenced complexity.
