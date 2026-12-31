---
nrhp_ref: '78002236'
name: Fox Hotel
state: oklahoma
county: harper
city: Laverne
address: Broadway and NE 1st St.
gers_id: d1c14161-4e4e-4ebe-b6df-f832a09705b1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held assumptive nearest footprint,
  score below 34
lon: -99.89343932
lat: 36.71094517
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002236.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002236.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002236
sculpt: sculpt.py
anchor:
  lon: -99.89343932
  lat: 36.71094517
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002495ce2c2ef958c0c9cc60e7015b4240b2ed597c2ff958c03b1279dc015b424059d306712ff958c02b57d350fe5a424066738baf2cf958c0dd8b7967fe5a4240d7cfacb62cf958c0c4fbbb88005b4240717731282ef958c0a081fd7c005b42402495ce2c2ef958c0c9cc60e7015b4240
  bbox:
  - -99.8935233
  - 36.7108861
  - -99.8933524
  - 36.7109956
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held assumptive nearest footprint,
    score below 34
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002236 — Fox Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1912 two-story frame clapboard hotel, square box plus smaller two-story east addition (52x42 ft overall), shingled hip roof, faced south, narrow porch with second-floor railinged balcony, 22 rooms; photos show white walls, dark hip roof, regular tall windows, two chimneys.

## Match decision

Chosen GERS `d1c14161-4e4e-4ebe-b6df-f832a09705b1` v2, score 15.7, dist 24.3 m,
area 142.0 m², sources OpenStreetMap, Microsoft ML Buildings.
nearest candidate 24.3 m SW, 15.0x12.0 m bbox vs nomination 15.8x12.8 m, ML height 4.7 m; score 15.7 below bar, assumptive nearest<=25 m at Broadway/NE 1st; identity_held.
Anchor = footprint ring vertex-mean (-99.89343932, 36.71094517), never the NRHP point
(-99.89331584099995, 36.711190274000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.0×12.0 m block (centre offset -0.12,0.4 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 6.2 m / total 8.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): east addition seam + enlarged chimneys/balcony. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 78002236 Fox Hotel
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: identity assumptive below bar (score 15.7, 24.3m, identity_held) despite size convergence; east addition and second chimney barely read
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story white clapboard hotel box with shingled hip roof, narrow porch/second-floor balcony and regular tall windows matches photo form well. Wrong-building risk dominates.
Regression/detail check: Windows regular tall, balcony railing present, chimney present, no spurious dormers/spire.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3/3.5/3/2 = 3.10
Verdict: HELD
Largest discrepancy: identity assumptive below bar (score 15.7, 24.3m, identity_held) despite size convergence; east addition and second chimney barely read
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (east addition seam + enlarged chimneys/balcony). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
