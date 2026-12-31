---
nrhp_ref: '77000093'
name: District Six Schoolhouse
state: vermont
county: Addison
city: Shoreham
address: N of Shoreham on Worcester Rd.
gers_id: f5df9b57-9ef2-433d-a8e6-6746f795e850
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Coursed-limestone
  palette, arched gable opening, marble block and centred corbelled chimney are present. Remaining: front
  door/small window in deep reveals render in trim colour and are almost invisible, side windows are regular
  blue grids vs the small boarded openings in the photo, chimney is a cream stub, and footprint remains
  oversize vs documented 25x20ft.'
lon: -73.29675843999999
lat: 43.93098972
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000093.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000093.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000093
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Coursed-limestone
    palette, arched gable opening, marble block and centred corbelled chimney are present. Remaining:
    front door/small window in deep reveals render in trim colour and are almost invisible, side windows
    are regular blue grids vs the small boarded openings in the photo, chimney is a cream stub, and footprint
    remains oversize vs documented 25x20ft.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3.5
  - 2.5
footprint_problem: footprint 10.2x8.9m larger than documented 25x20ft; model rooted in footprint
sculpt: sculpt.py
anchor:
  lon: -73.29675843999999
  lat: 43.93098972
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000729307d8fd5252c0395dbb5928f74540d2cf8a5efc5252c020cdfd7a2af74540786ae4a9fd5252c0845e24592cf74540a81c93c5fd5252c09c72e0302cf74540606d31e4fd5252c0ccc86a042cf745402bcd9ce4fd5252c0ccc86a042cf74540182e6123ff5252c09deee1372af7454048b2fd1aff5252c0e4b44c2b2af745402ae109bdfe5252c04a383ea429f7454030a1dd7cfe5252c0c126214729f74540729307d8fd5252c0395dbb5928f74540
  bbox:
  - -73.2968224
  - 43.9309189
  - -73.2966534
  - 43.9310409
publishable: false
---

# 77000093 — District Six Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- District Six Schoolhouse: small 20x25ft 1-story gable-roof coursed limestone rubble, wood-shingle roof (Sec.7).
- Front gable door and small window in deep reveals, arched opening in gable peak, marble block, corbelled brick chimney at ridgeline.

## Match decision

matched (score 37.4, 2.6m). Chosen f5df9b57-9ef2-433d-a8e6-6746f795e850 score 37.4, dist 2.6m,
area 91.6m2, Overture height 5.4, name None,
evidence ['dist 2.6m']. Anchor = footprint ring vertex-mean
(-73.29675843999999, 43.93098972), never the NRHP point [-73.29668034099996, 43.93103589000003].
Footprint problem: footprint 10.2x8.9m larger than documented 25x20ft; model rooted in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.2m/ridge 5.6m; Overture height 5.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.40/5** (massing_roof 3,
openings_bays 2, features 2.5, materials_color 2,
footprint_fit 2.5). Largest discrepancy: Footprint 10.2x8.9m oversize vs documented 25x20ft: coursed limestone rubble renders smooth beige, front door/small window in deep reveals overlap as irregular black shapes, arched gable opening and marble block are tiny, and corbelled chimney is offset/small under a brown roof.

Stage-5 changes, addressing that discrepancy first: Coursed limestone rubble stone texture/palette; front door and small window separated into deep trim reveals (generic overlapping sash removed), arched gable opening kept small, marble block beside door; corbelled brick chimney centred on ridge, narrower with corbel cap; wood-shingle roof tone.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: matched (score 37.4, 2.6m); footprint problem: footprint 10.2x8.9m larger than documented 25x20ft; model rooted in footprint.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 0042984f795c6286929ae3af8d79b136) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
