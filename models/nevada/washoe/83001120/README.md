---
nrhp_ref: 83001120
name: Neveda-California-Oregon Railway Locomotive House and Machine Shop
state: nevada
county: washoe
city: Reno
address: 401 E. 4th St.
gers_id: 5d3c8d15-f332-4c2e-853e-98d63afff10f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.80851545
lat: 39.5315882
eave_height_m: 5.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001120.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001120.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001120
anchor:
  lon: -119.80851545
  lat: 39.5315882
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000286618d2bcf35dc008d858d306c443402860e05ebef35dc0e0675c3810c443409da1139dc0f35dc07b18b5560fc443409ea74b10bff35dc0a488b1f105c44340286618d2bcf35dc008d858d306c44340
  bbox:
  - -119.8086312
  - 39.5314314
  - -119.8083997
  - 39.531745
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001120 — Neveda-California-Oregon Railway Locomotive House and Machine Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1889 one-story locomotive house/machine shop originally ~35x143 ft, rubble stone foundation, common-bond brick (east wall wood, later brick addition), gable slate roof formerly monitor skylights/clerestory removed, 8 vertical windows west elevation, south boarded vertical window + later horizontal window/glass door (Section 7; photo front facade looking north).

Cache: `cache-tranche2-5b/83001120-Text.pdf`, `83001120-Photos.pdf`, `83001120-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top by distance: 7.9 m, 399 m2 'Lead Dog Brewery' vs documented ~465 m2; east addition is separate candidate, not modelled. Anchor = footprint ring vertex-mean (-119.8085155, 39.5315882),
never the NRHP point. Footprint 399 m2, score 32.1, dist 7.9 m,
Overture name 'Lead Dog Brewery', sources ['OpenStreetMap'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 2 front bays, 8 side/rear bays, 1 floor(s),
   rect openings, features ['chimney', 'bands'].
3. Materials/refinement: palette/texture (brick), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 5.2 m, total 8.0 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height None checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge. See `JUDGE.md`.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 3/2.5/2.5/3/3 = 2.80 HELD. Largest discrepancy: 8 windows on every long side/rear (west only documented); undocumented chimney/quoins/bands/brackets; short vs 143ft.
Fix: Lengthened in footprint, 8 west windows only, east fewer, south boarded/horizontal/glass-door, rubble foundation, slate roof; generic features removed.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).
