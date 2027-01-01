---
nrhp_ref: 95001511
name: Vanatta Apartments
state: colorado
county: moffat
city: Craig
address: 660 Yampa Ave.
gers_id: b1c31f31-7bca-467a-879f-73b072f2d71a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.547658
lat: 40.517195
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001511.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001511.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001511
sculpt: sculpt.py
anchor:
  lon: -107.547658
  lat: 40.517195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ab5ad2510ee35ac01c25afce314244409b5775560be35ac01c25afce314244409b5775560be35ac080828b1535424440ab5ad2510ee35ac080828b1535424440ab5ad2510ee35ac01c25afce31424440
  bbox:
  - -107.547749
  - 40.517145
  - -107.547567
  - 40.517245
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001511 — Vanatta Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1924 two-story front-gabled wood-frame apartments 44x30ft concrete basement lap siding standing-seam metal roof exposed rafters, brick chimney south, east central vestibule 15-light door flanked 10-light windows tripartite sides short gable, evenly spaced 15-light French doors both stories east, molding band between stories, six-light window below gable peak knee braces, north/south paired 6/1 windows, west enclosed two-story gabled stairwell. Garage contributing not modelled (separate). Photos PDF viewed first page only in batch check.

## Match decision

Chosen GERS `b1c31f31-7bca-467a-879f-73b072f2d71a` v2, score 38.0, dist 2.0 m,
area 171 m², sources OpenStreetMap, Microsoft ML Buildings. score38 dist2.0m margin4.2 over 80m2 candidate; footprint 15.4x11.1m vs text 13.4x9.1m+vestibule/stairwell close, margin small flagged.
Anchor = footprint ring vertex-mean (-107.547658, 40.517195), never the NRHP point
(-107.54763138799996, 40.51712677000006).

## Model / stages / palette / heights

1 front-gable two-story block front east; 2 French doors east both floors, side paired windows, vestibule door; 3 vestibule gable, band, chimney, knee braces approx brackets. Palette pale lap siding metal roof.

Heights eave 6.2 m / total 9.0 m: Eave 6.2/total 9.0m two-story front gable; Overture 4.61m rejected.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 95001511 Vanatta Apartments (moffat, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Front-gable, French doors, vestibule and paired side windows match photo, but chimney floats detached above roof and some side windows float off wall.
footprintProblem: none

Footprint close to 44x30ft plus vestibule, small margin. Pale lap/metal palette plausible. Fix floating elements to pass.
