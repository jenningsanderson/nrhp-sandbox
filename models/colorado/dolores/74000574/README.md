---
nrhp_ref: '74000574'
name: Rico City Hall
state: colorado
county: dolores
city: Rico
address: NE corner of Commercial and Mantz Sts.
gers_id: 032b1056-3712-4a34-9150-e4723e166e88
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.0301637
lat: 37.6928557
eave_height_m: 8.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000574.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000574.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000574
sculpt: sculpt.py
anchor:
  lon: -108.0301637
  lat: 37.6928557
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000041bd7bfeb015bc0a5677a89b1d84240910bcee0ef015bc034f44f70b1d84240b56e83daef015bc07731cd74afd84240d9d138d4ef015bc0b96e4a79add842404ce141b3eb015bc02ae27492add84240041bd7bfeb015bc0a5677a89b1d84240
  bbox:
  - -108.030266
  - 37.692794
  - -108.030011
  - 37.692918
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 1.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000574 — Rico City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; match reassigned from nearest by corner/size, verify identity; roof gable arrangement simplified. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

Two stories plus full basement half above ground; cut red sandstone basement to main floor, light common red brick stretcher bond above; rectangular, front/back shorter than sides; originally high gables across front and back connected by high gable (later centre gable altered to shed for snow). Survey appendix in nomination describes parapet-gable/centre-door form. Photos PDF caption: front and west side of courthouse.

## Match decision

Chosen GERS `032b1056-3712-4a34-9150-e4723e166e88` v3, score 11.6, dist 28.4 m,
area 298.9 m², sources OpenStreetMap, Microsoft ML Buildings. REJECT nearest 113m2 20.8x5.4m strip SW of point (cae1eac8, dist17.8) as too narrow for courthouse; chosen 299m2 22x13m footprint NE of Commercial/Mantz corner (address NE corner), dist28.4 score11.6, size/orientation convergence; assumptive, flagged.
Anchor = footprint ring vertex-mean (-108.0301637, 37.6928557), never the NRHP point
(-108.03050347499999, 37.69262423600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0×22.0 m block on footprint axes (u at 90°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 8.6 m / total 12.2 m from nomination form and photo proportion.
Wall [0.62, 0.3, 0.22, 1] roof [0.35, 0.3, 0.28, 1] accent [0.85, 0.78, 0.68, 1] texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 74000574 Rico City Hall (dolores, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 2/2/1/3.5/3 = 2.30
Verdict: HELD
Largest discrepancy: Central front tower with pyramidal cap, dormers, arched central entry and parapet-gable front in NPS photo are absent; model is a plain long gable block with sparse lancet-like windows.
footprintProblem: none

Footprint reassigned (nearest strip rejected) is plausible 22x13m at NE corner but identity unverified, hence footprint only 3. Brick/sandstone palette correct in README. Fix: add central tower, dormers, 4-bay arched front, basement stone band, steps.
