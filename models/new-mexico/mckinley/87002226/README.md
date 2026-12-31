---
nrhp_ref: '87002226'
name: Cotton, C. N., Warehouse
state: new-mexico
county: mckinley
city: Gallup
address: 101 N. Third St.
gers_id: d21a3468-2fb7-4aa5-9951-47d1d57462e8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.74533866
lat: 35.52783242
eave_height_m: 7.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002226
sculpt: sculpt.py
anchor:
  lon: -108.74533866
  lat: 35.52783242
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005a21f653ad2f5bc022a57e839bc34140339298fbbf2f5bc07b713d6590c34140da21591bbe2f5bc0431b800d88c34140b625bc4eb42f5bc02332ace28dc34140f12900c6b32f5bc06513059f8bc34140e2a2a4d1ae2f5bc064d982948ec341405faae342af2f5bc04572e8e390c3414037514b73ab2f5bc0c1cf132a93c341405a21f653ad2f5bc022a57e839bc34140
  bbox:
  - -108.7460927
  - 35.5275895
  - -108.7448395
  - 35.5281834
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002226 — Cotton, C. N., Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1880s adobe warehouse long rectangular pitched corrugated-metal roof, truncated hipped-glass skylights at ridge, east brick facade (1963) obscuring adobe storefront, Manuelito statue over entrance, sandstone foundation, two south loading docks, stretches west parallel to tracks. Photo viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `d21a3468-2fb7-4aa5-9951-47d1d57462e8` v2, score 90.0, dist 0.0 m,
area 3604.5 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Cash Cow Homestore'.
score 90.0 point-in-footprint 'Cash Cow Homestore' but footprint merged (3604m2); warehouse portion modelled along tracks, flagged.
Anchor = footprint ring vertex-mean (-108.74533866, 35.52783242), never the NRHP point
(-108.74546855699998, 35.52785278700003).
Footprint problem: merged footprint; length approximated.

## Model / stages / palette / heights

1. Massing: footprint-rooted 20×80 m main block on footprint axes
   (u at -70°, front at +v, centre offset -2,-2), roof gable_v, plus documented wings/towers where present.
2. Openings/features: 3 front bays, 8 side bays, 1 floor(s), rect openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 7.0 m / total 11.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: east brick facade panel with stepped parapet, Manuelito statue as plinth/robed figure/head over entrance, hipped-glass skylights, loading platform/canopy, larger windows, sandstone foundation. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
east facade now brick-red (accent) against adobe stucco wall, Manuelito statue enlarged in pale stone with shoulders/head/arm, corrugated roof colour via baseColorFactor; merged footprint length unchanged. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
