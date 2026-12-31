---
nrhp_ref: '87002225'
name: Lebanon Lodge No. 22
state: new-mexico
county: mckinley
city: Gallup
address: 106 W. Aztec
gers_id: 195ff525-1a17-4303-9a0d-fd0f88ab8cf2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.7415563
lat: 35.5267651
eave_height_m: 8.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002225.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002225.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002225
sculpt: sculpt.py
anchor:
  lon: -108.7415563
  lat: 35.5267651
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e61e12be772f5bc0ea0b7ca070c341406a3414d2752f5bc04e4c721b68c3414060330a93732f5bc0ac20617369c34140dc1d087f752f5bc049e06af871c34140e61e12be772f5bc0ea0b7ca070c34140
  bbox:
  - -108.7416835
  - 35.5266146
  - -108.7414291
  - 35.5269156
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

# 87002225 — Lebanon Lodge No. 22

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1932 two-story flat-roof Decorative Brick blond brick, symmetrical facade, concrete parapet cap/band, embossed Masonic symbols, square metal casements decorative lintels/keystone shields/concrete sills, classical central entrance pediment/entablature four steps up. Photo viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `195ff525-1a17-4303-9a0d-fd0f88ab8cf2` v1, score 23.7, dist 16.3 m,
area 413.1 m², sources OpenStreetMap, Overture name None.
nearest 16.3m on Aztec Ave (score 23.7); merged 3367m2 block candidate rejected; assumptive nearest.
Anchor = footprint ring vertex-mean (-108.7415563, 35.5267651), never the NRHP point
(-108.74130819799996, 35.52678330100008).
Footprint problem: identity assumptive nearest.

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.4×28 m main block on footprint axes
   (u at 20°, front at +v, centre offset 1.3,-3.0), roof flat, plus documented wings/towers where present.
2. Openings/features: 3 front bays, 6 side bays, 2 floor(s), rect openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 8.6 m / total 9.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: dark casements (cream blank fixed), concrete cap+band, keystone shields/sills, Masonic disc+square/compass, columned pedimented entry, side reduced to 3 bays/party side blank. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
Masonic emblem enlarged with dark square-and-compass bars for legibility, blond brick via baseColorFactor+brick texture. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
