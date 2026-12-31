---
nrhp_ref: 262891
name: Wallace Farm
state: new-hampshire
county: coos
city: Columbia
address: 27 Wallace Rd.
gers_id: 6a36f9f0-2e7c-4211-94ff-f374042c55cd
overture_version: 4
status: held
lon: -71.5288208
lat: 44.8697952
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001353.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001353.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001353
sculpt: sculpt.py
anchor:
  lon: -71.5288208
  lat: 44.8697952
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000e411dc48d9e151c0aa4ab615566f4640ad4ece50dce151c0c4fa50b3516f4640668e9bd0dae151c06c45f69c4f6f464074345882d6e151c0a4e9a2d7556f46405133ff43d5e151c040868e1d546f4640e72620dcd3e151c04b427d26566f4640f7cd588fd6e151c0676325e6596f46403e46d49fd8e151c0c2a0f1e9566f4640e4ccc012d9e151c038d15389576f4640671e0ab0d9e151c0154328a5566f4640e411dc48d9e151c0aa4ab615566f4640
  bbox:
  - -71.529072
  - 44.8696171
  - -71.5285559
  - 44.869931
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (coos-0): assumptive northmost connected-farmstead
  outline inside NRHP polygon, candidates 216-269m from point, merged 492m2 outline;
  verify which outline is the farmstead (JUDGE)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (coos-0): assumptive northmost connected-farmstead
    outline inside NRHP polygon, candidates 216-269m from point, merged 492m2 outline;
    verify which outline is the farmstead (JUDGE)'
  sculptor_agent: 96a67e14-539c-4893-a3c9-17b0fa3efe3a
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001353 — Wallace Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

Connected farm assemblage beginning with main house to north, detached dairy barn south. Farmhouse two-story framed L-plan hipped roof, granite underpinning, clapboard/vinyl, five-bay facade west to US3 with center entry, ell with five bays, one-story north wing, wagon/carriage shed south of ell then horse barn. Photos 1-3 viewed (barns+house, house from road, five-bay front).

## Match decision

assumptive identity_held: all 4 candidates polygon-overlap 1.00 inside NRHP polygon (score 30, point 216-269m from farmstead); chosen northmost 6a36f9f0 as main-house/connected terminus per text 'beginning with Main House to north', rejecting southmost d3179df1 (detached dairy barn) and mid small/ell fragments; footprint is ML merged connected range, house modelled at NE end with ell/carriage range SW, rest of farm flagged. Chosen GERS `6a36f9f0-2e7c-4211-94ff-f374042c55cd` v4, score 30.0,
dist 268.7 m, area 492.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.5288208, 44.8697952), never the NRHP point
(-71.52837098160698, 44.867227044632244).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 32°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/domes/turrets, porch/steps as documented.

5. Fix round stage-5 (judge 3.00, merged outline modelled oversize / identity unresolved): identity cannot be resolved in geometry, so the connected range is now modelled at farmhouse scale inside the merged ML outline — main house shrunk from 14x15 m to 10x9.5 m with five-bay facade and centre entry, one-story north wing added as its own low gabled volume, ell kept five-bay, wagon/carriage shed (low, wide doors) distinguished from the taller horse barn (main door, hay-loft opening, eave board). Detached dairy barn remains outside this footprint and is not modelled. Regression check: regular sash rhythm per segment, no invented cupola/ornament.

Heights eave 6.0 m / total 9.0 m from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 01001353 Wallace Farm
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 3/4/2/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity/footprint unresolved: merged ML range modelled as house+ell+barn at oversize; verify which outline is the connected farmstead before refining.
footprintProblem: merged

Assumptive match: all candidates sit inside the NRHP polygon 216-269m from the point; northmost choice rests only on 'main house to north' text.
Five-bay two-story front with centre door matches the photo, but the 14x15m main block is far larger than a farmhouse in the 492m2 merged outline.
Ell and carriage/horse-barn range are generic hip/gable blocks; one-story north wing and detached dairy barn are not distinguished.
Entry porch/chimneys are plausible but undocumented in the evidence summary; white clapboard/dark roof are correct.

## Re-judge after stage 5
Re-judge scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity/footprint still unresolved: verify which outline is the connected farmstead; geometry alone cannot settle the assumptive northmost choice.
footprintProblem: merged
Main house is now farmhouse-scale (10x9.5m) with five-bay centre-entry front, one-story north wing added, and wagon shed distinguished from taller horse barn; sash rhythm regular per segment, no invented ornament.
Range segmentation inside the 492m2 merged ML outline remains inferred and detached dairy barn is (correctly) unmodelled.
Improvement vs prior mean 3.00 (+0.20), but footprint fit 2 keeps it HELD.
