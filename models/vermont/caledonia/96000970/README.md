---
nrhp_ref: '96000970'
name: St. Johnsbury Athenaeum
state: vermont
county: Caledonia
city: St. Johnsbury
address: 30 Main St.
gers_id: 89ad3639-34a2-48e4-a0ab-8ca9be3333f4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Two-stage mansard
  with dormers, tall arched entrance/windows, stone quoins and granite/brick texture fix the stage-3 steep-gable/plain-tan
  discrepancy; still held because the signature front mansard tower with round-arch dormer does not read
  (entrance face is flat with quoins), dormers render garbled, and the cross-plan gallery is simplified
  in the merged footprint.
lon: -72.021560075
lat: 44.418395358333335
eave_height_m: 10.6
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000970.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000970.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000970
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Two-stage mansard
    with dormers, tall arched entrance/windows, stone quoins and granite/brick texture fix the stage-3
    steep-gable/plain-tan discrepancy; still held because the signature front mansard tower with round-arch
    dormer does not read (entrance face is flat with quoins), dormers render garbled, and the cross-plan
    gallery is simplified in the merged footprint.
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: complex merged footprint; mansard approximated, gallery cross-plan simplified
sculpt: sculpt.py
anchor:
  lon: -72.021560075
  lat: 44.418395358333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000783c6a75b0152c0af7ec74b923546402dd38aca610152c0b0fac85290354640d48a259b610152c06391cb248f35464003c70a23620152c028a72cf98e354640f1ce4653620152c05dce5b2b903546408bcf53d3640152c0ec74d65d8f35464073d53c47640152c0e8f120e28b35464038d73043630152c00cc803368c354640212235ed620152c09098ea138a3546408721286d600152c000f26fe18a354640da649ea6600152c053bc804d8c354640f57695ff5a0152c0ff13121f8e3546400783c6a75b0152c0af7ec74b92354640
  bbox:
  - -72.0217789
  - 44.4182763
  - -72.0211791
  - 44.4185271
publishable: false
---

# 96000970 — St. Johnsbury Athenaeum

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Library (1871) two stories over full basement, rubble foundation, rock-faced granite ashlar/brick over timber frame, mansard roof with dormers in slate flanks; front 47ft on Main St, sides 95ft west (Section 7).
- Art Gallery (1873) extends 50ft west at NW portion, west elevation 25ft, cross-shaped gallery 37ft across bays, single tall story no dormers; 1924 1-story children's library addition SW, flat roof 30x35ft.
- East entrance up nine steps/5ft. Mansard approximated with steep gable + dormer row; footprint merges library+gallery+addition (702m2).

## Match decision

confident (point-in-footprint + name-sim 0.94 + polygon, score 143.4). Chosen 89ad3639-34a2-48e4-a0ab-8ca9be3333f4 score 143.4, dist 0.0m,
area 702.3m2, Overture height 15.4, name 'Saint Johnsbury Athenaeum',
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00', "name-sim 0.94 'Saint Johnsbury Athenaeum'"]. Anchor = footprint ring vertex-mean
(-72.021560075, 44.418395358333335), never the NRHP point [-72.02154112357265, 44.41843900743624].
Footprint problem: complex merged footprint; mansard approximated, gallery cross-plan simplified.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 10.6m/ridge 15.2m; Overture height 15.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.4 (massing/roof 2.5,
openings/bays 2.5, features 2.0, materials/color
2.0, footprint fit 3.0). Largest discrepancy:
Mansard approximated as steep gable with tiny dormers; rock-faced granite/brick Athenaeum rendered plain tan, tall arched windows/entrance and cross-plan gallery barely read. Identity: confident (point-in-footprint + name-sim 0.94 + polygon, score 143.4). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Library roof rebuilt as two-stage mansard with dormers in both slate flanks; tall arched entrance, over-entrance arch and tall arched side/gallery windows added; alternating stone quoins, foundation course and children's-library parapet added (gallery cross-plan roof bands omitted after render check); palette darkened to rock-faced granite/brick with ashlar texture and dark glazing.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
