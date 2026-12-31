---
nrhp_ref: '14000060'
name: Meeker I.O.O.F. Lodge--Valentine Lodge No. 47
state: colorado
county: rio-blanco
city: Meeker
address: 400 Main St.
gers_id: e29bab3d-2084-4ec0-ad23-c5691845dc54
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.9118065
lat: 40.039611
eave_height_m: 8.4
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000060
sculpt: sculpt.py
anchor:
  lon: -107.9118065
  lat: 40.039611
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008fc2f5285cfa5ac01de8a1b60d0544400e4c6e1459fa5ac0a583f57f0e0544404f2157ea59fa5ac0b9a7ab3b16054440d097defe5cfa5ac0310c5872150544408fc2f5285cfa5ac01de8a1b60d054440
  bbox:
  - -107.911926
  - 40.039481
  - -107.911687
  - 40.039741
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000060 — Meeker I.O.O.F. Lodge--Valentine Lodge No. 47

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; match reassigned from nearest sheds, footprint short of 117ft total. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos(in text).

## Evidence

Two-story red brick rectangular, one-story rear section; two-story portion approx 51x77ft, one-story adds 40ft total 51x117ft; rubble stone/concrete foundation, segmental-arched windows except main facade storefronts, stepped-down flat roof; main facade three bays giant-order brick pilasters, arches to 3/4 height, 2/2 storefront windows, double-entry wood doors middle bay, single door west bay; second floor two windows per bay, corbelling, sandstone sills, dentiled frieze, IOOF sandstone plate (lettering not modelled); east side 5 first/7 second windows, rear section 3 windows. Photos embedded in Text PDF (Photos PDF 1p).

## Match decision

Chosen GERS `e29bab3d-2084-4ec0-ad23-c5691845dc54` v2, score 25.9, dist 14.1 m,
area 432.4 m², sources OpenStreetMap, Microsoft ML Buildings. REJECT nearest 40m2 shed 205d20ab dist10.9 and 38m2 ML fragment; chosen 432m2 26.5x16.2m dist14.1 score25.9, width matches 51ft, length covers two-story+part rear; assumptive flagged.
Anchor = footprint ring vertex-mean (-107.9118065, 40.039611), never the NRHP point
(-107.91190490299999, 40.03935590400005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.5×26.0 m block on footprint axes (u at 99°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 8.4 m / total 8.9 m from nomination form and photo proportion.
Wall [0.6, 0.29, 0.21, 1] roof [0.34, 0.33, 0.32, 1] accent [0.82, 0.74, 0.62, 1] texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 14000060 Meeker I.O.O.F. Lodge--Valentine Lodge No. 47 (rio-blanco, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3.5/2.5/2/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Three-bay giant-order pilaster front with arches, storefronts, corbelling/dentiled frieze and IOOF plate are not legible; model is a plain two-story block plus rear section with sparse side windows.
footprintProblem: too-small

Photos PDF not digitized (placeholder); judged vs Section 7/README. Footprint reassigned, length short of 117ft total. Red brick palette correct.
