---
nrhp_ref: '87002215'
name: Rex Hotel
state: new-mexico
county: mckinley
city: Gallup
address: 300 W. Sixty-sixth
gers_id: e7ffeedc-7789-41f0-9b4c-60d6a038fb10
overture_version: 1
status: finished
held_reason: null
lon: -108.74441835
lat: 35.5272916
eave_height_m: 8.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002215.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002215.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002215
sculpt: sculpt.py
anchor:
  lon: -108.74441835
  lat: 35.5272916
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000017c15a10a52f5bc0580ee32483c34140a5ebd33ba62f5bc0e1af6e6182c3414053245f09a42f5bc045662e7079c34140c4f9e5dda22f5bc0bcc4a2337ac3414017c15a10a52f5bc0580ee32483c34140
  bbox:
  - -108.7445211
  - 35.5271435
  - -108.7443156
  - 35.5274397
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002215 — Rex Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1910 two-story Stone Commercial sandstone, hipped roof behind brick cornice, dentil stone cornice, seven upper windows east, two north + one over NE diagonal corner entrance, storefronts north, arched doorway south-east side, chimneys. Photo viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `e7ffeedc-7789-41f0-9b4c-60d6a038fb10` v1, score 36.2, dist 3.8 m,
area 230.9 m², sources OpenStreetMap, Overture name 'Gallup History Museum'.
score 36.2 nearest 3.8m, now 'Gallup History Museum'; narrow 231m2 footprint fits corner hotel (7 windows east side, 2 north).
Anchor = footprint ring vertex-mean (-108.74441835, 35.5272916), never the NRHP point
(-108.74437902599999, 35.52738167900003).
Footprint problem: none major; diagonal corner entry simplified.

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.5×30 m main block on footprint axes
   (u at 20°, front at +v, centre offset -0.6,-3.2), roof hip, plus documented wings/towers where present.
2. Openings/features: 2 front bays, 7 side bays, 2 floor(s), rect openings, door at t=0.85.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 8.0 m / total 10.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: hip roof lowered/set back behind parapet with dentil cornice, diagonal chamfered corner entrance with window over, darker stone, seven east windows kept/one party side blank. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
hip lowered and set back behind raised parapet (no exposed dark slab), sandstone stone texture + darker stone colour via baseColorFactor. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
