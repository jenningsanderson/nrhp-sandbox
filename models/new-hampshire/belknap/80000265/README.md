---
nrhp_ref: 80000265
name: House by the Side of the Road
state: new-hampshire
county: belknap
city: Tilton
address: 61 School St.
gers_id: 781f8490-01c0-4906-9f48-e9ddede99621
overture_version: 2
status: finished
held_reason: null
lon: -71.589599817
lat: 43.447731717
eave_height_m: 3.5
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000265.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000265.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000265
sculpt: sculpt.py
anchor:
  lon: -71.589599817
  lat: 43.447731717
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002f9f515fbbe551c0a038db3752b94540f899c46abde551c0f450db8651b945407c7b7ce7bce551c0ae68ce554eb9454076340ef5bbe551c0a8bf03a84eb9454023f197bbbbe551c091b17f434db94540299dfea2bae551c0d80121a34db945402f9f515fbbe551c0a038db3752b94540
  bbox:
  - -71.5896861
  - 43.4476704
  - -71.5895164
  - 43.4478216
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 60b01c62-c3a4-4a2a-ac1c-e7b61e9916c2
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000265 — House by the Side of the Road

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence

Text + Photos viewed: c.1783 late-18th-c. New England cape, 1.5-story 5-bay center-hall, clapboard, Greek Revival center door rectangular sidelights, 6/6 sash, gable roof one interior chimney corbel cap, rear ell from kitchen. Photo: facade 2 windows-door-2 windows, steep roof, gable-end window, ell behind east end with door/windows.

## Match decision

Assumptive nearest: 781f8490 score24.3 dist15.7m area140.7m2 only candidate <=25m (others >230m, school etc rejected); irregular outline = cape + rear ell merged. identity_held.
Chosen GERS `781f8490-01c0-4906-9f48-e9ddede99621` v2, score 24.3, dist 15.7 m,
area 140.7 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.589599817, 43.447731717), never the NRHP point
(-71.58947998599996, 43.447542172000055).

## Model / stages / heights

1. Massing rooted in footprint outline on u-axis at 20°.
2. Openings/features per evidence above; unseen elevations follow documented rhythm.
3. Refinement: bands/cornices, chimneys/cupola/porch/steps as documented; lettering not modelled.
5. Stage-5 fix (`rounds/stage-5.gltf` = candidate): brick interior chimney with corbel course (accent=brick, glass dark), granite foundation bands, Greek Revival door surround (pilasters, entablature, rectangular sidelights), corner pilasters and cornice/frieze band. Identity still assumptive.

Heights eave 3.5 m / total 6.3 m from nomination form and
photo proportion. Gaps/inference flagged in match decision. Mapillary not used.

## Judge reviews

# Judge review — 80000265 House by the Side of the Road
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Make interior chimney brick with corbel cap and add granite foundation/Greek Revival door surround.
footprintProblem: unsure-match
1.5-story five-bay cape with rear ell matches photo and irregular merged outline plausibly.
Facade 2-window/door/2-window rhythm and gable-end windows are regular and documented.
Ell door/windows present, but chimney is white accent and sidelights/cornice detail are absent.
Only candidate within 25 m at 15.7 m; identity assumptive, footprint 3.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Confirm assumptive identity; door reads brick-red from shared accent material.
footprintProblem: unsure-match
Brick corbelled interior chimney, granite foundation bands, Greek Revival pilasters/entablature and rectangular sidelights address the prior discrepancy without disturbing the regular five-bay cape rhythm or rear ell. Identity remains assumptive nearest at 15.7 m, capping footprint fit at 3. Improvement from prior mean 3.40.
