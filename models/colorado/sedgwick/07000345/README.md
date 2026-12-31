---
nrhp_ref: 1835237
name: Sedgwick County Courthouse
state: colorado
county: sedgwick
city: Julesburg
address: 315 Cedar St.
gers_id: 79744be6-feb3-44f3-a776-173f6bb00c60
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.2647899
lat: 40.988385442857144
eave_height_m: 11.8
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000345.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000345.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000345
sculpt: sculpt.py
anchor:
  lon: -102.2647899
  lat: 40.988385442857144
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000881fad7bf59059c0456fa763847e444013e11577f29059c08aa427767e7e444061e35531f09059c0b8921d1b817e44403234434fef9059c01d10d720827e444002c177f6f09059c0b0f14f5f857e4440a872da53f29059c0431b800d887e4440881fad7bf59059c0456fa763847e4440
  bbox:
  - -102.2649831
  - 40.9882343
  - -102.2646063
  - 40.988527
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000345 — Sedgwick County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; none; 2002 annex/garage not modelled. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Rectangular buff brick/terra-cotta courthouse 3-story central block 2-story wings raised basement, flat roof shallow parapet dentil/basketweave cornice, terra-cotta sill/lintel bands, tall north chimney. Photo1 viewed.

## Match decision

Chosen GERS `79744be6-feb3-44f3-a776-173f6bb00c60` v2, candidate #0, score 108.4, dist 0.0 m,
area 518.2 m², name Sedgwick County Offices, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.73 'Sedgwick County Offices'"].
Footprint problem: none; 2002 annex/garage not modelled.
Anchor = footprint ring vertex-mean (-102.2647899, 40.988385442857144), never the NRHP point [-102.26483244199994, 40.98828079400005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.8×22.1 m block on footprint axes (u at 131.8°,
   front at +v), flat roof, eave 11.8 m / total 12.8 m.
2. Openings/features: 5 front bays, 3 floor(s), rect windows, central door;
   features: chimney,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.78, 0.62, 0.44, 1] roof [0.45, 0.42, 0.4, 1],
   texture brick/terra-cotta. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 07000345 Sedgwick County Courthouse

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 3.5, features 2.5, materials/color 3.5, footprint fit 4 (mean 3.30)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: 3-story central block vs 2-story wings differentiation lost in one tall block; dentil/basketweave cornice and terra-cotta bands not legible
footprintProblem: none
