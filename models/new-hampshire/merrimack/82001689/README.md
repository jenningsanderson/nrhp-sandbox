---
nrhp_ref: 82001689
name: First Congregational Church of Boscawen
state: new-hampshire
county: merrimack
city: Boscawen
address: King St.
gers_id: 455a9eca-d345-4f6d-a27a-d6a0a5ce3f0c
overture_version: 2
status: finished
held_reason: null
lon: -71.62895735
lat: 43.3219687375
eave_height_m: 7.8
total_height_m: 21.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001689.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001689.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001689
sculpt: sculpt.py
anchor:
  lon: -71.62895735
  lat: 43.3219687375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000043c6a35442e851c00718a76b37a9454007d968ef42e851c02046088f36a945409135d9f541e851c0bb3e181d35a94540976b764941e851c07fc40a1236a94540da6674513ee851c01cf79caa31a945401788f94d3ce851c09207228b34a94540c11bd2a840e851c07d0e87003ba94540375d05e742e851c0e3271fcc37a9454043c6a35442e851c00718a76b37a94540
  bbox:
  - -71.6290854
  - 43.3218282
  - -71.6286807
  - 43.3221131
publishable: true
footprint_problem: none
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
  sculptor_agent: 608e3c9a-8b64-4110-ab5b-ff1107b05948
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001689 — First Congregational Church of Boscawen

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; footprint includes rear basement/selectmen extension NW of 44x70ft church block. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1799/1839 Greek Revival frame church 44x70ft, high brick basement/town hall extending beyond rear (north) wall under low roof, south gable temple front: Doric corner pilasters, entablature/pediment, pair doors flanked by 12/12 windows, three 12/12 above, broad 7 granite steps; sides three widely spaced 16/16 windows; rear shed extension + 12/12 gable window; three-stage steeple at front ridge: square panelled stage, belfry openings with Doric corner pilasters, octagonal spire/finial/weathervane; three chimneys (front corners + rear). Photos viewed: east side and south front.

## Match decision

Chosen 455a9eca v2 score53.0 dist3.6m area457.6m2, Overture name Boscawen Congregational Church; confident. Main block u-1..19.9 x v-2..11.9 = 20.9x13.9m matches 70x44ft; NW appendage u-10.7..-1 is rear basement/selectmen extension, modelled low. Rejected ce2d9b82 62.5m2 house 33.8m.
Anchor = footprint ring vertex-mean (-71.62895735, 43.3219687375), never the NRHP point
(-71.62865389999996, 43.321943101000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -45.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.

Heights eave 7.8 m / total 21.5 m from nomination form/dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001689 First Congregational Church of Boscawen
Judge agent: 0b95d887-58a4-4c64-8755-92cbbff34b2d (separate judge)
Scores: M/O/F/Mat/FP = 4/4/4/3/3 = 3.60
Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: High brick basement is a dark grey band with no east basement doors/windows; render it brick-red and add the documented basement openings.
footprintProblem: none

Main block 20.9x13.9m matches the documented 70x44ft church; the NW footprint appendage is correctly modelled as the low rear basement/selectmen extension, hence footprint fit 3 not higher.
South temple front has corner pilasters, pair of doors flanked by windows, three windows above and seven granite steps as described.
Three widely spaced tall side windows, rear gable window and three chimneys match; steeple stages, belfry arches, octagonal spire and weathervane read well.
Entablature/pediment detail is simplified to a door hood and band.
