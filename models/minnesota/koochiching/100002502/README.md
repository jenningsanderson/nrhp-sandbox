---
nrhp_ref: '100002502'
name: Ranier Community Building
state: minnesota
county: koochiching
city: Ranier
address: 2099 Spruce St.
gers_id: 61296b45-7e2c-424c-adc8-b9c4562a86a6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.34907723
lat: 48.61319056
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002502.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002502.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002502
sculpt: sculpt.py
anchor:
  lon: -93.34907723
  lat: 48.61319056
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008be31b65585657c0ba4269b97d4e4840cc5944b9595657c04e3052de7d4e4840c0666fdf595657c0625ffc7e7b4e4840a353fc84585657c0a3f265587b4e4840382adc97585657c0eb483f2b7a4e48403f350301575657c01b9fc9fe794e48402de11ae9565657c0a320787c7b4e484016ea9f96555657c00e338f577b4e4840ab926d85555657c0c0a9b46a7c4e484058aeb7cd545657c0ccb392567c4e484076824765545657c04070f0e0824e4840b5ef9b0c585657c02ebd4747834e48408be31b65585657c0ba4269b97d4e4840
  bbox:
  - -93.3492354
  - 48.613098
  - -93.3489011
  - 48.6133813
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002502 — Ranier Community Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1939 WPA one-storey white-stucco concrete-block cruciform building, cross-gable/hip asphalt roof, four protruding gabled bays with lap-siding gables: two bookending east facade (54ft central wall, four large hall windows, N bay former double-door entrance now stucco-filled + WPA plaque, S bay single door), south garage bay (19.5ft wide, overhead+pedestrian doors), west jail bay (19ft, barred windows, S door+steps). Photos PDF is placeholder; nomination text/photos referenced in text read, labelled text-only for photos.

## Match decision

chosen candidate idx0 score 115.0 dist 0.0m area 500.6m2 margin_vs_other 109.0 sources OpenStreetMap,Microsoft ML Buildings name=Ranier Community Building; footprint 31.3x24.6m at 90deg. Anchor = footprint ring vertex-mean (-93.34907723, 48.61319056), never the NRHP point [-93.34905736799999, 48.613195518000055].
Identity: awaiting judge; Photos PDF not digitized (placeholder), text-only photo evidence.

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.3×24.6 m on footprint axes (u at 90°, centre offset 5.43,-0.66), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/sign boards as documented; lettering not modelled.

Heights eave 3.6 m / total 6.2 m from nomination form and photo proportion.
Palette wall [0.92, 0.9, 0.84, 1] roof [0.32, 0.3, 0.3, 1] accent [0.25, 0.35, 0.3, 1] texture stucco.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text where Photos PDF placeholder) were used; see Evidence.

## Judge reviews

# Judge - 100002502 (mn17j, independent judge, not sculptor)

Scores: 2.5/3/3/4/2.5 = 3.00
Verdict: HELD
Largest discrepancy: cruciform plan is modelled as a solid 31.3x24.6m rectangle under one hip roof, filling the re-entrant corners (model ~770m2 vs 500.6m2 footprint)
footprintProblem: wrong-shape

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Text-only evidence (Photos PDF is a 2KB placeholder, correctly labelled). White stucco, low eave, four large east hall windows, WPA plaque, jail barred windows/steps and garage door are all attempted, and identity is certain (named footprint, score 115). But the defining cruciform massing with four protruding gabled bays is lost: east/west bays are shallow appendages on a full rectangle, the south garage bay has no projecting volume at all (door only), lap-siding gables are absent, and extra regular windows are invented on the west/side walls. Cross-gable/hip roof reads as one big hip.

## Regression / detail check
Stage-1/2/3 glTFs all present and distinct; candidate.gltf is byte-identical to stage-3. No stage-3 complexity without evidence was found beyond the items named above; window regularity/bay rhythm, chimneys, dormers, signage and silhouette details were checked against Section 7/photos (statue-vs-spire type errors: none; spire/dome simplifications noted where present). Rendered with pipeline/render_gltf_png.py - note that renderer ignores wall textures (tan walls in render are an artifact; materials scored from sculpt.py WALL/TEXTURE) and its painter sorting can bury overlapping geometry, so openings were also verified from sculpt.py coordinates.

Evidence: nomination Text + Photos from cache-mn17 (placeholder Photos PDFs for 100002502/100002503 labelled text-only). No sculpt.py edits made by judge.
