---
nrhp_ref: '92001819'
name: Vogt, Evon Zartman, Ranch House
state: new-mexico
county: mckinley
city: Ramah
address: 1 mi. S of Ramah, 500 ft. E of NM 53
gers_id: d160bc3a-5715-4647-b447-4d0fe8828834
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.48395182
lat: 35.12080447
eave_height_m: 3.3
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001819.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001819.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001819
sculpt: sculpt.py
anchor:
  lon: -108.48395182
  lat: 35.12080447
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c2590009f91e5bc0e072abd6788f4140c8a06efbf91e5bc0e23c9cc0748f414098f15b19f91e5bc0ca428534748f4140c84a8226f81e5bc034b9bd49788f4140c2590009f91e5bc0e072abd6788f4140
  bbox:
  - -108.4840077
  - 35.1207338
  - -108.4838959
  - 35.1208752
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001819 — Vogt, Evon Zartman, Ranch House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Single-story irregular vernacular bungalow, sandstone/adobe walls, asphalt gable roofs, enclosed wooden south front porch with awning windows, bay window east kitchen, large external sandstone/lava chimney west gable, varied windows, faces south. Photos viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `d160bc3a-5715-4647-b447-4d0fe8828834` v4, score 38.2, dist 1.8 m,
area 78.6 m², sources Microsoft ML Buildings, Overture name None.
score 38.2 nearest 1.8m; footprint 79m2 is part of irregular house, model at fuller house extent centred near anchor.
Anchor = footprint ring vertex-mean (-108.48395182, 35.12080447), never the NRHP point
(-108.48398978399996, 35.120831243000055).
Footprint problem: fragment footprint vs irregular full plan.

## Model / stages / palette / heights

1. Massing: footprint-rooted 16×10 m main block on footprint axes
   (u at 180°, front at +v, centre offset 0,1.5), roof gable_u, plus documented wings/towers where present.
2. Openings/features: 5 front bays, 3 side bays, 1 floor(s), rect openings, door at t=0.25.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 3.3 m / total 5.9 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: irregular L volumes/intersecting gables, enclosed porch with awning-window band, prism bay window, large external chimney, varied sparse windows. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
sandstone stone texture/colour via baseColorFactor, dark lava chimney (was cream trim), asphalt gables; no building photo/identity provisional unchanged. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
