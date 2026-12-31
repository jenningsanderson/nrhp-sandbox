---
nrhp_ref: '78001832'
name: Luhan, Mabel Dodge, House
state: new-mexico
county: taos
city: Taos
address: Luhan Lane
gers_id: a935a2a3-ab5e-455d-a4c9-0088c648f40f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.56490921
lat: 36.40850179
eave_height_m: 3.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001832.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001832.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001832
sculpt: sculpt.py
anchor:
  lon: -105.56490921
  lat: 36.40850179
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000006380441328645ac0d7fbe82f4f344240c2fbaa5c28645ac079f9e7b34d3442405d50df3227645ac091836d1f4d344240f12087d228645ac001fc53aa443442409776c5e729645ac05ab7e63345344240c17fa9552a645ac06d14a3f84234424039d384ed27645ac038ed73c6413442404b581b6327645ac00d0632964434424057aab0be26645ac0a76ed34444344240a60bb1fa23645ac0b2fff0a9523442408e0b62fb24645ac0a67f492a53344240db2f44f325645ac00e43f5204e3442406380441328645ac0d7fbe82f4f344240
  bbox:
  - -105.5650839
  - 36.4082573
  - -105.564696
  - 36.408788
publishable: false
footprint_problem: merged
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
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001832 — Luhan, Mabel Dodge, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Mabel Dodge Luhan Big House: adobe compound from two small houses around central entrance court, L-shaped living/dining/kitchen wing with portal across front, corner fireplaces, second-story bedrooms + third-story sun room (former open sleeping porch, exterior stair), adobe/log-cabin/storage additions, placita, solid facade small openings on St Teresa house. Photos viewed: house behind wall/trees, long portal with benches.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `a935a2a3-ab5e-455d-a4c9-0088c648f40f` v4, score 22.3, dist 17.7 m,
area 652.9 m², name None, evidence ['dist 17.7m'].
Top candidate score22.3 dist17.7m area652.9m2 NE of NRHP point; published exact location of Big House (36.408408,-105.564967) falls inside this footprint, supporting identity over SW candidate. Merged compound incl. smaller houses; provisional.
Anchor = footprint ring vertex-mean (-105.56490921, 36.40850179), never the NRHP point
(-105.56512114799995, 36.40812041600003).
Footprint problem: merged compound footprint; smaller houses not separable.

## Model / stages / palette / heights

1. Massing: footprint-rooted 61.63×19.43 m plan on footprint axes
   (u at 250.0°, front at +v), flat roof, eave 3.6 m / total 8.6 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 3.6 m / total 8.6 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

L-wing/east/south-west volumes around entrance court; long portal with benches attached to L-wing face; second story + third-story sun room stepped with windows on their faces; exterior stair; exterior openings on footprint edges. Remaining: compound splits inferred.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Merged compound shell demoted to a low outline wall; L wing split around a light entrance court, east wing and demoted south-west house separated, long portal with thicker columns/beam and larger benches attached to the L-wing face, doors/windows proud on wing faces, second story and third-story sun room stepped with enlarged windows, wider exterior stair; stucco with explicit baseColorFactor. Compound volume splits inside the merged footprint are inferred placement, not documented fact. Remaining: merged footprint.
