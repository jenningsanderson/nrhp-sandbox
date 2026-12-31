---
nrhp_ref: '87002583'
name: Wickersham, David, House
state: arizona
county: graham
city: Safford
address: 1101 Fifth Ave.
gers_id: 0435d87e-ae80-4809-9a1c-a359a899e2c6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.71209533
lat: 32.82725475
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002583.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002583.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002583
sculpt: sculpt.py
anchor:
  lon: -109.71209533
  lat: 32.82725475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006d16d45c936d5bc0b4626eade5694040c6cecaac946d5bc085ded1b5e5694040018b57b4946d5bc0dfed8b95e2694040c6449440946d5bc021af0793e269404043c29c45946d5bc0a5ad0095e06940409eba4d13916d5bc08738317fe069404057ddd90d916d5bc05666a5a4e26940407480bb47916d5bc080e552a6e2694040f702b342916d5bc0490ed8d5e46940409795815e936d5bc02cc71ae4e46940406d16d45c936d5bc0b4626eade5694040
  bbox:
  - -109.7122012
  - 32.8271636
  - -109.7119784
  - 32.8273227
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002583 — Wickersham, David, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1930 Craftsman Bungalow wood frame shingle siding 1.5 stories 40x30ft, low-pitch gable shed dormer central brick chimney, wide overhang exposed rafters, eight-light multi-pane over single windows, six-light door, verandah porch square wood columns on brick piers triangular knee braces; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `0435d87e-ae80-4809-9a1c-a359a899e2c6` v2, score 35.4, dist 22.8 m,
area 297.5 m², name 'David Wickersham House', sources OpenStreetMap, Microsoft ML Buildings.
2 contributing; garage/porte-cochere not modelled
Anchor = footprint ring vertex-mean (-109.71209533, 32.82725475), never the NRHP point
(-109.71242475099996, 32.82740157200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.2×18.1 m block on footprint axes (u at -14.2°),
   gable_u roof, eave 3.8 m / total 6.6 m.
2. Openings/features: 4-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (full),
   1 chimney(s), cornice band, dormer; lettering not modelled.
5. Fix round (stage-5): shrunk to 40x30 ft; verandah porch square columns on brick piers with knee braces attached, wide shed dormer, central chimney, exposed-rafter brackets. Modelled block 12.2x9.1 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.72, 0.62, 0.48, 1] / roof [0.4, 0.34, 0.28, 1], texture wood, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002583 Wickersham, David, House (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: verandah porch on square columns/brick piers with knee braces and the shed dormer are missing (posts detached); 24.2x18.1 m for 40x30 ft (footprint 297.5 m2, rectangle/footprint = 1.47)
footprintProblem: too-big

Evidence: 1930 Craftsman Bungalow shingle siding, 1.5 storeys, low gable, shed dormer, central brick chimney, wide overhang/exposed rafters, verandah porch. Render is an oversized plain gable block; dormer/porch/rafters unreadable. Palette plausible. Detail: 1.5-storey dormer and verandah are identity features; garage/porte-cochere correctly not modelled.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: verandah porch is only a corner glimpse and exposed-rafter brackets/knee braces unreadable; block centred inside a 297.5 m2 footprint
footprintProblem: too-big

Documented 40x30 ft size, wide shed dormer, central chimney and attached verandah columns/piers improve stage-3. Craftsman porch/rafter identity and window rhythm remain weak; shingle palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
