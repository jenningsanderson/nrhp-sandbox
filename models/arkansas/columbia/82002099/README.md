---
nrhp_ref: '82002099'
name: Turner, Kate, House
state: arkansas
county: columbia
city: Magnolia
address: 709 W. Main St.
gers_id: 015ab4f2-f7a7-42a3-956f-6ac255d65509
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.24830265
lat: 33.26699445
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002099.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002099.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002099
sculpt: sculpt.py
anchor:
  lon: -93.24830265
  lat: 33.26699445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009016c2c5e54f57c0bb63b14d2aa24040bc8ad69be24f57c0bb63b14d2aa24040bc8ad69be24f57c0ee92dd712fa240409016c2c5e54f57c0ee92dd712fa240409016c2c5e54f57c0bb63b14d2aa24040
  bbox:
  - -93.2483992
  - 33.266916
  - -93.2482061
  - 33.2670729
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 4.0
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

# 82002099 — Turner, Kate, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; embedded nomination photos viewed where present)

1904 Kate Turner House: 2.5-storey horizontal-weatherboard wood frame on brick piers, Queen Anne/Colonial Revival, steep hip roof with cross gable and gabled dormer, NW chamfered projecting bay with imbricated-shingle gable, NE semicircular bay with imbricated second storey terminating in bell-cast cupola above hip roof, one-storey flat-roof wrap-around porch with semicircular portico, round columns on square blocks, full entablature, oval-light door with transom. Section 7 read; embedded photos limited. Photos PDF in cache is an invalid placeholder for this tranche;
evidence is the Text PDF (Section 7 + embedded photo pages). Mapillary not used.

## Match decision

Score 90.0 point-in-footprint, area 311.7m2, 18.0x17.4m, margin 78.0. Definite.
Chosen GERS `015ab4f2-f7a7-42a3-956f-6ac255d65509` v4, area 311.7 m².
Anchor = footprint ring vertex-mean (-93.24830265, 33.26699445), never the NRHP point
(-93.24829974499994, 33.266923973000075). Frame u at 0°, 18.0×17.3 m footprint bbox
(centre offset u0.0/v0.0 m from anchor, folded into frame transform).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows, porch/portico/dormers as documented.
3. Refinement: bands/cornices, chimneys, columns, steps, signage band
   (lettering not modelled) as documented.

Heights eave 7.6 m / total 11.2 m from storey count and photo
proportion. Palette wall [0.88, 0.85, 0.78, 1] roof [0.32, 0.3, 0.3, 1] accent [0.18, 0.22, 0.28, 1],
texture clapboard. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge — 82002099 Turner, Kate, House

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/4/3/3 = 3.00
Verdict: HELD
Largest discrepancy: front windows/door float north of the inset facade, and the NE semicircular bay is an oversized full cylinder with a large cone cupola swallowing the corner
footprintProblem: complex

Identity: definite point-in-footprint score 90, 015ab4f2-f7a7-42a3-956f-6ac255d65509; footprint rectangular/complex.

Critique: Steep hip + cross gable, chamfered NW bay prism, wrap-around porch with round columns on both fronts, dormer and bell-cast cupola concept are present; weatherboard palette is plausible but colour is inferred. Rectangular ML footprint cannot carry the bays/porch precisely. Regression/detail: openings regular but misplaced; cupola is a cupola not a spire/statue, though overscaled; no invented chimneys/signage.
