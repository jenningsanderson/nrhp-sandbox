---
nrhp_ref: '78000554'
name: Hubbs House
state: arizona
county: mohave
city: Kingman
address: 4th and Golconda Sts.
gers_id: 39f4b65f-08b6-4d71-b085-980605c7af00
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05277024
lat: 35.18565641
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000554.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000554.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000554
sculpt: sculpt.py
anchor:
  lon: -114.05277024
  lat: 35.18565641
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000bc00a02f62835cc0cc8f0942c3974140ce71c9cc60835cc0aeec2708c39741409f1b3ff960835cc05c566133c097414034547bc75f835cc07a6f0c01c0974140bdad4f945f835cc025372ff3c2974140284a9ddb5f835cc049b1edfec29741400aecd6d75f835cc084c99e4ec3974140a5828aaa5f835cc0f4305981c69741402e1b423a61835cc0b8d0f0c1c6974140331d95f661835cc0d040d1e1c6974140bc00a02f62835cc0cc8f0942c3974140
  bbox:
  - -114.0528678
  - 35.185547
  - -114.0527087
  - 35.1857569
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000554 — Hubbs House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1891 one-story three-room L-shape adobe house, cross-gable roof, clapboard sheathing over adobe, wide-overhang wood-shingle roof covered corrugated metal, enclosed porches NW corner+east side, frame additions along south, paired 2/2 double-hung north, one chimney for fireplace between east rooms; original 30x50ft. Photos 1+3 viewed.

## Match decision

Chosen GERS `39f4b65f-08b6-4d71-b085-980605c7af00` v1, score 50.7, dist 4.2 m,
area 223.3 m², sources OpenStreetMap.
Named 'Hubbs Head Start' score50.7 dist4.2m area223.3m2 name-sim0.59; margin 34.8.
Anchor = footprint ring vertex-mean (-114.05277024, 35.18565641), never the NRHP point
(-114.05286516099994, 35.185608279000064). Identity confidence: defensible (point-in/name/score).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.9×14.5 m block on footprint axes (u at 84.2°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): 30x50ft L-shaped adobe core delineated by a seam and base/clapboard bands, east/south additions lowered under a separate shed roof, wide overhanging eaves, paired 2/2 north windows on the core wall. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 3.6 m / total 5.8 m from form stories + photo proportion.
Palette wall [0.72, 0.68, 0.6, 1] / roof [0.55, 0.54, 0.52, 1] / accent [0.35, 0.3, 0.25, 1], texture clapboard, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 78000554 Hubbs House (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: 21.9 m footprint with additions overwhelms the original 30x50 ft L-shaped adobe core
footprintProblem: merged

## Critique
Cross-gable, enclosed porches and chimney are present, but clapboard-over-adobe, wide overhangs and paired 2/2 north windows are generic, and south frame additions blur the L-plan. Named candidate helps identity; footprint likely merged with later additions.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: merged 21.9 m footprint/additions still overwhelm the original 30x50 ft L-shaped adobe core
footprintProblem: merged

### Critique
Core seam, adobe base/clapboard bands, lowered east/south additions under a separate shed roof, wide eaves and paired 2/2 north windows delineate the core better, but the modelled whole remains an elongated merged volume and clapboard-over-adobe is only banding. Named candidate helps identity, not footprint fit.

### Regression / detail check
Vs stage-3: delineation is evidence-based; banding is stripe-like and windows remain sparse but regular. Cross-gable/porch/chimney silhouette retained, no invented detail.
