---
nrhp_ref: '91001924'
name: Hope Lutheran Church
state: north-dakota
county: Grant
city: Elgin
address: W of ND 49 S of Lake Tschida
gers_id: 8ed1689f-9500-44f2-a73d-eb84e8d30a2b
status: finished
held_reason: null
lon: -101.86220302000001
lat: 46.50018072
eave_height_m: 3.9
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001924.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001924.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001924
quality:
  verdict: PASS
  score: 3.9
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 75f6c361-7ce7-446f-bfd8-cbd82f137011
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4
  - 3.5
  - 4
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -101.86220302000001
  lat: 46.50018072
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000000016bd52e7759c0feed57a6044047400c2252d32e7759c0e0641bb803404740ef810cd32d7759c0c9224dbc03404740adc090d52d7759c0e6ab89aa0440474089eaad812d7759c00f2b37ac044047408f06a6892d7759c0677e35070840474054eb58002e7759c096ba1a8f08404740f4b171b32e7759c043bcbf8b08404740fa57a0272f7759c02cc2a8ff07404740f43ba81f2f7759c0d46eaaa40440474000016bd52e7759c0feed57a604404740
  bbox:
  - -101.8622531
  - 46.5001135
  - -101.8621525
  - 46.5002612
publishable: true
---

# 91001924 — Hope Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Hope Lutheran Church (1898-1902), west of ND 49 south of Lake Tschida, Elgin vicinity.
Evidence read/viewed: Section 7 + Photos PDF pp.1-6 (1991): rectangular
single-story gabled, troweled cement plaster over native sandstone slabs
23in thick, no basement; side walls 34'3in, south wall 24'3in, three-sided
sanctuary/apse north 11'7in behind pulpit, 9ft angled walls; three evenly
spaced 2/2 double-hung windows each side (34.5x63.5in), single identical
window in apse; wood-frame gables lap-sided extending slightly for beadboard
soffit, eave returns, simple decorative truss on gabled (south) end, plain
wooden cross at peak; cedar shingles, small brick chimney centre of gable,
metal ridge caps; entry vestibule (vorhausl) REMOVED 1956 - not modelled,
contemporary double doors south; cemetery/parsonage/barn not modelled.
Footprint south bump read as entry platform/ML, modelled as low slab only.
Match: point-in-footprint, named 'Stone Church', 111.0m2.
Anchor = ring vertex-mean. Frame u east, v north; entry south, apse north.

Chosen GERS `8ed1689f-9500-44f2-a73d-eb84e8d30a2b` v1, score 104.1, 0.0m from
NRHP point, 111.0m2, sources ['OpenStreetMap']. Identity: certain: point-in-footprint, Overture name Stone Church.
Anchor = footprint ring vertex-mean (-101.86220302000001, 46.50018072), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 3.9m, total 7.4m. Single-story stone church: eave 3.9m/ridge 6.8m/cross 7.4m from Section 7 dims (side walls 34'3in, south wall 24'3in, windows 34.5x63.5in) + 1991 photos; no Overture height.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (re-judge pending)

Addressing judge's largest discrepancy (roof overshoot + invented entry
slab): gable overhang clipped to shallow soffit with metal ridge cap, apse
roof rebuilt with hipped breaks and clipped eaves, entry platform slab
removed (single step, doors at grade), double doors light-coloured with
diamond-light panels and no plaque/transom, plaster lightened toward
whitewash, triangular decorative truss, smaller brick chimney. Regression
check vs stage-3: window count/rhythm unchanged. Quality verdict/front
matter unchanged — independent re-judge pending.
