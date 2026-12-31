---
nrhp_ref: 04001588
name: St. Joseph Apache Mission Church
state: new-mexico
county: otero
city: Mescalero
address: 626 Mission Trail
gers_id: c0b866ec-0592-46f6-9597-9a1dd09b5774
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.76758548
lat: 33.15495862
eave_height_m: 15.2
total_height_m: 24.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001588.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001588.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001588
sculpt: sculpt.py
anchor:
  lon: -105.76758548
  lat: 33.15495862
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000580394861a715ac0fb952941da934040e8d2646b22715ac03dcd6ed2d99340406b3e535422715ac0511cf631d5934040e21291ab22715ac0695ec42dd593404089f83da022715ac0dcc3b9e1d2934040ba6b09f920715ac08ef85ff8d29340402bc82a0021715ac034c1cb67d4934040f2b0506b1a715ac0281312c4d4934040580394861a715ac0fb952941da934040
  bbox:
  - -105.7677411
  - 33.1548731
  - -105.7672375
  - 33.1550981
publishable: false
footprint_problem: offset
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

# 04001588 — St. Joseph Apache Mission Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1920-39 Late Gothic Revival solid sandstone church, cruciform 131x60ft, eaves 50ft, ridge 80ft, bell tower SW corner cross at 103ft, west facade double doors segmental arch, three 15ft windows above, buttresses, south 22x12ft window sets, barrel-tile roof, parapeted gables with white crosses. Photos 1-2 viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `c0b866ec-0592-46f6-9597-9a1dd09b5774` v2, score 16.3, dist 173.2 m,
area 875.7 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Saint Josephs Mission'.
reassigned by name: 'Saint Josephs Mission' candidate 173.2m from NRHP point (point offset NE); size 876m2/bbox 47x25 fits 131x60ft cruciform church; no nearer church candidate.
Anchor = footprint ring vertex-mean (-105.76758548, 33.15495862), never the NRHP point
(-105.76807411899995, 33.156781110000054).
Footprint problem: NRHP point 173m off; footprint larger than sanctuary (includes tower/buttress envelope).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.3×40 m main block on footprint axes
   (u at 90°, front at +v, centre offset -1.2,5.4), roof gable_v, plus documented wings/towers where present.
2. Openings/features: 3 front bays, 4 side bays, 1 floor(s), arch openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 15.2 m / total 24.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: cruciform nave+transept massing with crossing gables, three 15ft west windows, belfry openings, single tall Gothic side system (competing small windows removed), stepped buttresses. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
stepped full-depth buttresses, east chancel Gothic window + gable cross (east was blank), sandstone stone texture + barrel-tile roof colour via baseColorFactor; centre offset/anchor unchanged. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
