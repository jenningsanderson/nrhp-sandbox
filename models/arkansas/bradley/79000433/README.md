---
nrhp_ref: '79000433'
name: Adams-Leslie House
state: arkansas
county: bradley
city: Warren
address: S of Warren
gers_id: cf46cdf4-223a-4b77-b70d-4dee07a6748b
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -92.09486456
lat: 33.5206761
eave_height_m: 6.8
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000433.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000433.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000433
sculpt: sculpt.py
anchor:
  lon: -92.09486456
  lat: 33.5206761
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000006ea9de75110657c0fba24e8aa0c24040d4ea50f20f0657c006a1bc8fa3c2404062404008120657c022aef776a6c24040ec432800100657c0e4277a85aac2404027874f3a110657c060cd5c3bacc24040505ce910130657c0cd61ad90a8c240403edaeed4120657c03f4ba13da8c24040ea1d13ce130657c07b832f4ca6c24040bb12dca3120657c0b212f3aca4c24040251fbb0b140657c00679e2dea1c240402c55585f130657c0c070f8eea0c24040c74accb3120657c0f4c53945a2c240406ea9de75110657c0fba24e8aa0c24040
  bbox:
  - -92.0949735
  - 33.5205243
  - -92.0947233
  - 33.5208811
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000433 — Adams-Leslie House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized; photos in Text PDF viewed; Mapillary none in Warren)

1903-04 two-storey gabled frame house, basically rectangular with projecting bay on front (west) elevation and shed addition rear, two-storey porch from projecting bay to SW corner (lower roof round turn at SW corner, bracketed turned posts, frieze, ogee cornice, panelled area above; upper turned/bracketed posts, straight balustrade), corner pilasters, gable vergeboards with fish-scale/diamond shingles, Eastlake-cut attic vents (different each gable), wide butt-jointed window/door trim, asymmetrical windows, narrow weatherboard, aluminium windows, enclosed ell rear porch + shed addition, panelled fireplaces (chimneys inferred). Historic photo viewed: 2-storey porch across front, gable left, chimney.

## Match decision

Chosen GERS cf46cdf4-223a-4b77-b70d-4dee07a6748b v4, score 38.3, dist 1.7 m, area 434.2 m2, sources Microsoft ML Buildings. score 38.3, dist 1.7 m, margin 25.2; but 434.2 m2 ML outline is a diagonal merged band (23x39 m bbox) far larger than the house - likely house+porch+vegetation/outbuilding merged. Identity of location high, footprint fit complex/merged, flagged identity_held. Model massing placed within band along its NE axis.
Anchor = footprint ring vertex-mean (-92.09486456, 33.52067610), never the NRHP point (-92.09475907999996, 33.520556629000055).
Note: statewide arkansas-matches.json had no candidates for most Bradley refs (Overture part-43 not yet fetched by coordinator); candidates here were extracted by this tranche from the same Overture 2026-12-16.0 release, part-00043, Bradley envelope only, into cache-bradley (southern refs 03001454/07000956 from existing part-42 candidates).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: porch/tower/chimneys/bands/signage as documented; lettering not modelled (Stage 3).

u at 48 deg along footprint band, v NW; main block u=-10..12 v=-5..5 gable ridge u, projecting bay + two-storey porch SW/front (v=-5 side, u=-10..2), shed rear, chimneys stage 3. Front orientation inferred from footprint axis - flagged.
Heights eave 6.8 m / total 9.5 m inferred from storeys/photo proportion (Overture height: 3.647766590118408). Palette from materials list/photo; colours not stated in text are inference. Gaps/inference flagged in held_reason and above; unseen elevations follow documented rhythm. Mapillary: searched Warren (0 panoramas within 400-500 m), not used.

## Judge reviews

# Judge review — 79000433 (Bradley County, Arkansas)

Independent judge (not the sculptor), stage-3 candidate compared with nomination
Section 7 and nomination photos in cache-bradley (Photos PDFs not digitized).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 2.5/3/3/3.5/1.5 = 2.7
Verdict: HELD
Largest discrepancy: 22 m-long main block fills a merged diagonal ML band far larger than the house; massing is stretched along the footprint axis
footprintProblem: merged

Two-storey porch, projecting bay, rear shed, attic vents and chimneys are present and the pale weatherboard palette is plausible, but the house is elongated into a long blank-ended block, porch covers only half the front, asymmetrical fenestration is rendered as a regular grid, and front orientation is inferred from the merged footprint rather than evidence. Identity_held / footprint merged in README. Regression/detail: windows too regular for the documented asymmetry; porch round SW turn and Eastlake vents not shown.
