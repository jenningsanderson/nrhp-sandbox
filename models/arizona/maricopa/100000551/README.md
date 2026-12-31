---
nrhp_ref: '100000551'
name: Peoria High School Old Main
state: arizona
county: maricopa
city: Peoria
address: 11200 N. 83rd Ave.
gers_id: d54b1a64-d08e-4418-bf5f-620485a3f6c5
overture_version: 1
status: finished
held_reason: null
lon: -112.23885556
lat: 33.58707557
eave_height_m: 9.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000551.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000551.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000551
sculpt: sculpt.py
anchor:
  lon: -112.23885556
  lat: 33.58707557
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000001777cdf5470f5cc04fa786472ccb404009336dff4a0f5cc0e96b4c3e2ccb404080947dfc4a0f5cc0cde847c329cb4040a484059c4a0f5cc0f767f5c429cb4040bcc6d3974a0f5cc0223bca1c26cb4040c61dcaab4e0f5cc06a01351026cb404007df45a94e0f5cc02f6585c723cb40409c25b7dc4f0f5cc047a753c323cb40401387c7d94f0f5cc0f53e9f1221cb4040968224a24e0f5cc0483dfa1521cb4040cc22b9a14e0f5cc060c77f8120cb4040d29d712b4e0f5cc0b40d92f41fcb404001ce4186440f5cc043f68b2320cb4040b38fba42440f5cc090792e9d20cb40407eef2543440f5cc0d1f2f22a21cb404084b2953c430f5cc025f14d2e21cb4040d8b0f03f430f5cc0775902df23cb404013c60556440f5cc0235ba7db23cb4040d1048a58440f5cc040deab5626cb40406ae85553480f5cc087a4164a26cb404052a68757480f5cc09d64abcb29cb40408ed8ddf2470f5cc0322482cc29cb40401777cdf5470f5cc04fa786472ccb4040
  bbox:
  - -112.2392494
  - 33.5869127
  - -112.2384788
  - 33.5872888
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000551 — Peoria High School Old Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed where digitized)

1922 Spanish Colonial Revival Old Main, two stories + daylight basement, T plan: main classroom building 190x65ft E-W, 40ft-wide auditorium wing extending 69ft north from rear, truncated cross-hipped clay tile roof with corniced eaves, small stair wings at E/W ends with matching hipped tile roofs, auditorium flat roof clay-tile coping parapets, stucco over concrete/brick, terra-cotta ornament, Churrigueresque front (south) facade, centered entrance. Text+figures read.

## Match decision

Chosen GERS `d54b1a64-d08e-4418-bf5f-620485a3f6c5` v1, score 39.5, dist 0.5 m,
area 1627.2 m², sources OpenStreetMap, USGS Lidar, margin vs best other candidate 18.9.
score39.5 dist0.5m area1627.2m2 name 'Old Main Building', bbox71.5x41.6 fits T plan+stair wings; margin 18.9.
Anchor = footprint ring vertex-mean (-112.23885556, 33.58707557), never the NRHP point
(-112.23891999999995, 33.58729200000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.

Palette wall [0.86, 0.8, 0.68] / roof [0.62, 0.36, 0.26] / dark glass [0.08, 0.11, 0.15],
texture stucco. Heights eave 9.0 m / total 12.2 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 100000551 Peoria High School Old Main (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read with figures; Photos PDF placeholder, text/figures-only judgement. Identity confident: named Old Main footprint.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 4.0/4.0/3.5/3.5/4.0 = 3.80
Verdict: PASS
Largest discrepancy: Churrigueresque terra-cotta ornament is simplified to a trim entry surround with a disc, and the truncated cross-hip is approximated by a hip with a flat trim ridge cap
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

T plan extent matches the footprint bbox, two stories plus daylight-basement window row, main classroom block with corniced eaves, E/W stair wings with hipped tile roofs, auditorium wing with flat roof and tile-coping parapet band, centered arched entry and regular two-story bays all match Section 7. Stucco palette/TEXTURE (renderer-ignored) and clay-tile roofs are correct; dark glass only accent.

## Regression + detail check

Regression/detail: stair wings, auditorium parapet and entry arch are evidenced; openings regular/on-plane, no floating/bowtie openings, no unevidenced tower/cupola. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.
