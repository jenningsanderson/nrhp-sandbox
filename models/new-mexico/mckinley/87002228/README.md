---
nrhp_ref: '87002228'
name: US Post Office
state: new-mexico
county: mckinley
city: Gallup
address: 201 S. First St.
gers_id: 0d941371-b817-485c-bc30-00c095b566b2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.74084937
lat: 35.52749875
eave_height_m: 7.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002228.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002228.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002228
sculpt: sculpt.py
anchor:
  lon: -108.74084937
  lat: 35.52749875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c26a2c616d2f5bc014b1886187c341402e3bc43f6c2f5bc036cea62380c3414047ffcbb5682f5bc0d591239d81c341409b594b01692f5bc03a234a7b83c341400053060e682f5bc0fef0f3df83c3414047ffcbb5682f5bc05b5d4e0988c341401747e5266a2f5bc0b5a84f7287c34140f92d3a596a2f5bc0d28db0a888c34140c26a2c616d2f5bc014b1886187c34140
  bbox:
  - -108.741051
  - 35.527348
  - -108.740726
  - 35.527608
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002228 — US Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1933 old US Post Office, Mediterranean/Decorative Brick/Spanish Pueblo mix, one high story front two rear, truncated hipped clay-tile roof, tall side wings, Mediterranean tower SE quadrant, corbeled portal with concrete columns/wood corbels, stairs with balustrades, 8-lite casements concrete frames. Photo viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `0d941371-b817-485c-bc30-00c095b566b2` v2, score 90.0, dist 0.0 m,
area 587.0 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
score 90.0 point-in-footprint, 587m2, almost square as described.
Anchor = footprint ring vertex-mean (-108.74084937, 35.52749875), never the NRHP point
(-108.74084713099995, 35.52749581000006).
Footprint problem: portal orientation simplified to front face.

## Model / stages / palette / heights

1. Massing: footprint-rooted 28×28 m main block on footprint axes
   (u at -70°, front at +v, centre offset -4.0,1.7), roof hip, plus documented wings/towers where present.
2. Openings/features: 6 front bays, 5 side bays, 2 floor(s), rect openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 7.2 m / total 11.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: shrunk to 24x24 footprint, tower moved to photo corner/smaller, corbeled portal with concrete columns/corbels/beam/tile shed/stairs/balustrades, one high front casement row (two rows removed), dark glass. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
tile hip lowered/less dominant, tower cap lowered, blond brick + muted clay tile via baseColorFactor+brick texture. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
