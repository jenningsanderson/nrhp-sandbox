---
nrhp_ref: '82000200'
name: Franklin School
state: idaho
county: ada
city: Boise
address: 5007 Franklin Rd.
gers_id: ad032eb7-5204-4c1b-b86e-79445a1dafef
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.2453368090909
lat: 43.602074145454544
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000200
sculpt: sculpt.py
anchor:
  lon: -116.2453368090909
  lat: 43.602074145454544
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001700000096af7037ad0f5dc0ce7234a20fcd4540d7cfacb6ac0f5dc02e7b6d910fcd45406c4a6881ac0f5dc0269820d912cd454065dde45caf0f5dc097676f3a13cd4540fa9cbb5daf0f5dc08b2f7f2a13cd45404f7f51ddb70f5dc08a9f104b14cd4540ae9e93deb70f5dc06d2a413514cd4540db583fecbb0f5dc0c6e5d3be14cd4540f9122a38bc0f5dc04b7a731310cd45402a1900aab80f5dc093b6a79a0fcd45400da43094b80f5dc01b0a44f410cd4540d21bee23b70f5dc0cee2c5c210cd4540fcb1a437b70f5dc0f2bee0890fcd4540cd785be9b50f5dc022156b5d0fcd454097c1bdd7b50f5dc03fccb96f10cd4540989647edb40f5dc0bc1bb05010cd4540d96eccfcb40f5dc0b7d4415e0fcd45409475ee2cb00f5dc058e6adba0ecd4540883dfe1cb00f5dc06f6afbb20fcd45404de03197af0f5dc039b35da10fcd45401757a6a9af0f5dc07c04487e0ecd4540a703594fad0f5dc040ec962e0ecd454096af7037ad0f5dc0ce7234a20fcd4540
  bbox:
  - -116.245863
  - 43.6019953
  - -116.2449039
  - 43.6021956
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000200 — Franklin School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-story stucco-over-brick building with flat roof line and symmetrical facade...central recessed entry...small canopy...windows ranged in bands...parapet...central bay stepped slightly forward"; two-story then one-story brick additions to right. Photo from northwest.

## Match decision

Chosen ad032eb7 v4 dist20.8 area1123m2 is the western ML segment of the school complex south of Franklin Rd; eastern segment 19d1f653 (21.7m) is the continuation of the same complex, rejected as the anchor footprint because the documented additions lie in the western segment; original block inset at east end, additions west. Hence one-of-several.
Anchor = footprint ring vertex-mean (-116.2453368090909, 43.602074145454544), never the NRHP point
(-116.24491127999994, 43.602326928000025).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 8.2 m / total 9.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.82, 0.78, 0.7, 1], roof [0.45, 0.44, 0.42, 1],
accent [0.10, 0.14, 0.18, 1], texture stucco; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Exact seam between original and additions inferred from text/photo; ornament simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/2/2/3/3 = 2.6
Verdict: HELD
Largest discrepancy: small square windows and a barely legible central entry replace the documented window bands, stepped central bay and canopy
footprintProblem: one-of-several

The flat-roofed original-plus-additions stepping and western-segment footprint are broadly right, and one-of-several alone is not a cap. However the symmetrical facade, tall banded/triple multi-light windows, recessed entry and parapet ornament are not convincingly modelled, additions are largely blank from behind, and stucco versus brick additions are not differentiated.

Fix round (stage-5, one round, scores/verdict unchanged): facade windows rebuilt as triple multi-light bands on both floors (original + brick additions, additions now brick-tone vs stucco original); stepped central bay given wider canopy on scroll brackets, shield disc and parapet ornament blocks; rear openings added; south edges pulled inside segment outline (documented stepped entry/canopy still project north of the ML segment edge). Plinth cap clipped.

## Re-judge (stage-5)

Scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: central recessed entry, canopy and shield remain barely legible against the long symmetrical facade
footprintProblem: one-of-several

Candidate byte-identical to stage-5. Triple multi-light window bands on both floors, stucco original differentiated from brick additions, rear openings and parapet ornament are now present, and one-of-several is not a cap; entry identity and flat brown roof cap keep it below pass.
