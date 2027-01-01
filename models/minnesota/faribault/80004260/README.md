---
nrhp_ref: '80004260'
name: Kremer, Peter, House
state: minnesota
county: faribault
city: Minnesota Lake
address: Main and 4th Sts.
gers_id: 46b73ff0-9b9e-480e-91cf-e72956300642
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.83289178
lat: 43.84275615
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004260.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004260.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004260
sculpt: sculpt.py
anchor:
  lon: -93.83289178
  lat: 43.84275615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b43c0fee4e7557c0ce88d2dee0eb4540d1217024507557c09f0436e7e0eb45400ddefc2b507557c03be9d89cdeeb4540c0153f7c4f7557c0be6bd097deeb45407e54c37e4f7557c0a61595c3ddeb4540ebe5779a4c7557c0b21f73afddeb45408bc635994c7557c011b2e20adeeb45402daa8fd14b7557c09434da05deeb4540bb4d6eca4b7557c034deb133e0eb45405b84189e4d7557c0ed174740e0eb4540d2e5289b4d7557c03f2a0f1ce1eb45401f7d38ed4e7557c0a5654925e1eb4540b43c0fee4e7557c0ce88d2dee0eb4540
  bbox:
  - -93.8330183
  - 43.8427028
  - -93.8327509
  - 43.8428084
publishable: false
footprint_problem: wrong-shape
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004260 — Kremer, Peter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1906 red-brick 2.5-storey Queen Anne, limestone foundation, stone lintels/sills/water table, irregular plan complex hip/gable roof, 3-storey circular tower conical roof+finial, full front porch pedimented portico square posts, front gable tripartite multipane window, rear enclosed entry. Photo SW perspective viewed.

## Match decision

Chosen GERS `46b73ff0-9b9e-480e-91cf-e72956300642` v2, score 24.2, dist 29.2 m,
area 200.5 m², sources OpenStreetMap, Microsoft ML Buildings. REJECT point-in Orange Door commercial 369m2 and Friendly Dutchman; chosen name-matched Kremer House Library & Museum 200m2 at 29.2m, identity by name, footprint deep incl rear addition.
Anchor = footprint ring vertex-mean (-93.83289178, 43.84275615), never the NRHP point [-93.83268735799999, 43.84245339900008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.5×21.4 m frame (u at 89°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 7.0 m / total 10.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80004260 (mn20j, independent judge, not sculptor)

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: deep 11.5x21.4m footprint stretches the Queen Anne house and rear addition, compressing the front tower/gable/porch composition
footprintProblem: wrong-shape

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Circular conical tower+finial, front gable, pedimented porch and red brick are the right identity features; tripartite multipane gable window, stone lintels/water table and irregular hip/gable roof are weak, side walls largely blank. Name-matched footprint includes rear addition.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
