---
nrhp_ref: '79001544'
name: La Luz Pottery Factory
state: new-mexico
county: otero
city: La Luz
address: 2 mi. (3.2 km) E of La Luz
gers_id: a7ed842c-2390-45f1-953b-e5385c853b97
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.90302248
lat: 32.9792673
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001544.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001544.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001544
sculpt: sculpt.py
anchor:
  lon: -105.90302248
  lat: 32.9792673
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b02c87cccb795ac04599b278567d4040cf20f422c9795ac0807d1931587d404016cdb9cac9795ac07810960c5b7d4040a96cb30ccc795ac0c00a4b97597d40407470fac4cb795ac079a63c5f587d40408c3cff2ccc795ac0f7c7201c587d4040b02c87cccb795ac04599b278567d4040
  bbox:
  - -105.9030869
  - 32.9792014
  - -105.9029014
  - 32.9793411
publishable: false
footprint_problem: wrong-identity
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001544 — La Luz Pottery Factory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

La Luz Pottery Factory complex (1929-42): stone/adobe/frame residences, kiln with 20ft cylindrical tile chimney, warehouse, drying room; first residence one-story rectangular field stone, clay-tile gable roof, pot chimney, stuccoed west wall painted 'La Luz Pottery'. Photos 1-2 viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `a7ed842c-2390-45f1-953b-e5385c853b97` v3, score 21.1, dist 18.9 m,
area 155.4 m², sources OpenStreetMap, Overture name None.
nearest 18.9m (score 21.1) on La Luz Canyon complex; assumptive - which complex building the footprint is, is unverified; model is the stone residence in Photo 2.
Anchor = footprint ring vertex-mean (-105.90302248, 32.9792673), never the NRHP point
(-105.90271388099995, 32.97927652800007).
Footprint problem: complex: multiple structures, matched footprint identity within complex provisional.

## Model / stages / palette / heights

1. Massing: footprint-rooted 17×12 m main block on footprint axes
   (u at 180°, front at +v, centre offset -3.2,-1.5), roof gable_u, plus documented wings/towers where present.
2. Openings/features: 5 front bays, 3 side bays, 1 floor(s), rect openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 3.4 m / total 5.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: sign moved to west gable end as stucco panel with letter bars, kiln+20ft tile chimney and low warehouse added for complex, sliding door/porch, darker stone, steeper tile gable. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
sign reduced to single painted-letter row + underline (letter-grid no longer reads as windows), darker field-stone wall with stone texture + clay-tile roof via baseColorFactor; identity provisional unchanged. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
