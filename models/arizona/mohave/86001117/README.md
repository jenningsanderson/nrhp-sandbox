---
nrhp_ref: '86001117'
name: Building at 218 Spring
state: arizona
county: mohave
city: Kingman
address: 218 Spring St.
gers_id: a614ae00-1056-428d-8ef7-8e310fc890ba
overture_version: 4
status: finished
held_reason: null
lon: -114.0550942
lat: 35.19163537
eave_height_m: 4.0
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001117.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001117.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001117
sculpt: sculpt.py
anchor:
  lon: -114.0550942
  lat: 35.19163537
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000061a7583588835cc0dd499fb18a9841402ba803b488835cc03909a52f849841401beac1ee85835cc0cf1033a0839841400f56ad9685835cc0b48eaa2688984140c7d45dd985835cc002881634889841400968c7b285835cc0bf4a992f8a98414061a7583588835cc0dd499fb18a984140
  bbox:
  - -114.0552187
  - 35.1915169
  - -114.0550286
  - 35.1917326
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001117 — Building at 218 Spring

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

c.1917 Bungalow apartment/lodging house 70x40ft 1 story, rusticated concrete block, hip asphalt-shingle roof open cut rafter ends, 1/1 double-hung concrete sills/lintels, central entry under porch, hip-roof porch east side/front extension of house roof on square concrete posts. Form+photo read/viewed.

## Match decision

Chosen GERS `a614ae00-1056-428d-8ef7-8e310fc890ba` v4, score 90.0, dist 0.0 m,
area 333.1 m², sources Microsoft ML Buildings.
Point-in-footprint score90 dist0 area333.1m2; margin 60.3.
Anchor = footprint ring vertex-mean (-114.05509420, 35.19163537), never the NRHP point
(-114.05506528199999, 35.19156539000005). Identity confidence: defensible (point-in/name/score).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.2×15.5 m block on footprint axes (u at 82.9°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): hip-roof porch completed as a house-roof extension across front and east side on square concrete posts, cut rafter ends, concrete sills/lintels, central entry. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 4.0 m / total 6.2 m from form stories + photo proportion.
Palette wall [0.68, 0.6, 0.52, 1] / roof [0.46, 0.43, 0.4, 1] / accent [0.34, 0.29, 0.24, 1], texture ashlar, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001117 Building at 218 Spring (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: hip-roof porch as house-roof extension on east/front is only partially realised
footprintProblem: none

## Critique
Point-in footprint, one-story hip massing, rusticated block palette and square concrete posts are convincing; central entry and 1/1 rhythm regular. 70x40 ft plan vs 333 m2 footprint is somewhat large, and cut rafter ends/concrete sills-lintels are not legible.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: footprint is somewhat large for the documented 70x40 ft plan and rusticated block reads plain
footprintProblem: none

### Critique
Hip-roof porch completed as a house-roof extension across front and east side on square concrete posts, with cut rafter ends, concrete sills/lintels and central entry, matching the form/photo. Point-in footprint, one-story hip massing and regular 1/1 rhythm are convincing.

### Regression / detail check
Vs stage-3: improvement, no window regression; porch posts/rafter ends are documented. Hip silhouette continuous as documented, no invented chimney/dormer detail.
