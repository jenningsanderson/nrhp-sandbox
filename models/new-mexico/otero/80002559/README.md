---
nrhp_ref: '80002559'
name: Garcia, Juan, House
state: new-mexico
county: otero
city: La Luz
address: Tularosa St.
gers_id: d550e355-1da6-423a-a124-1b6fec69ab57
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.94211724
lat: 32.97808181
eave_height_m: 3.4
total_height_m: 4.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002559.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002559.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002559
sculpt: sculpt.py
anchor:
  lon: -105.94211724
  lat: 32.97808181
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a99ac5304c7c5ac075560bec317d4040d932cf004d7c5ac082d6b26b317d4040ebb765764c7c5ac0b85109f42e7d404045685fd4497c5ac017821c94307d40406f9f55664a7c5ac08d367d2c337d40409e7c7a6c4b7c5ac0ec866d8b327d404056cd188b4b7c5ac06fc1ad16337d4040d34785564c7c5ac03980d998327d4040a99ac5304c7c5ac075560bec317d4040
  bbox:
  - -105.9421999
  - 32.9779954
  - -105.9420062
  - 32.9781242
publishable: false
footprint_problem: wrong-identity
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002559 — Garcia, Juan, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Nomination Text not digitized; Photos 13/16,15/16 viewed: one-story flat-roof adobe/stucco house, east facade to Tularosa St, small rectangular windows, parapet, trees/yard. Form inferred from photos only.
Nomination availability: Text not digitized (placeholder PDF); Photos cached PDF read/viewed.

## Match decision

Chosen GERS `d550e355-1da6-423a-a124-1b6fec69ab57` v4, score 23.8, dist 16.2 m,
area 154.7 m², sources Microsoft ML Buildings, Overture name None.
nearest 16.2m on Tularosa St (score 23.8); top-scored 'La Luz Post Office' 189.5m rejected as wrong building (road-name artefact); assumptive nearest.
Anchor = footprint ring vertex-mean (-105.94211724, 32.97808181), never the NRHP point
(-105.94190617799995, 32.977917587000036).
Footprint problem: text not digitized; identity assumptive nearest.

## Model / stages / palette / heights

1. Massing: footprint-rooted 14×16 m main block on footprint axes
   (u at -90°, front at +v, centre offset -2.5,-1.6), roof flat, plus documented wings/towers where present.
2. Openings/features: 4 front bays, 4 side bays, 1 floor(s), rect openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 3.4 m / total 4.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: L-plan prism traced to footprint (no 224m2 box overfill), invented entry porch removed, small irregular windows per photos, stepped parapet. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
adobe stucco colour via baseColorFactor+light texture, second parapet step + wood door lintel; identity assumptive/no digitized text unchanged. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
