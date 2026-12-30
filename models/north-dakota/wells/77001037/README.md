---
nrhp_ref: '77001037'
name: Wells County Courthouse
state: north-dakota
county: Wells
city: Fessenden
address: Railway St., N.
gers_id: 04c1109f-fb6a-4246-989b-b2f17bfc1e6b
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Paired chimneys/corbeled
  parapet gables now present but overscaled as portal frames with dark void; facade gable/legend, half-timbered
  dormer and turret still weak vs photo.
lon: -99.6253789
lat: 47.648981
eave_height_m: 8.6
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001037
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Paired chimneys/corbeled
    parapet gables now present but overscaled as portal frames with dark void; facade gable/legend, half-timbered
    dormer and turret still weak vs photo.
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 4
  - 3
sculpt: sculpt.py
anchor:
  lon: -99.6253789
  lat: 47.648981
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000452071e04e858c0cbfe2f8d15d347403e473f7507e858c0894be9f417d3474084d3275e0ae858c0f73361a010d347404adeef0607e858c03ae7a7380ed3474026dafa8e06e858c08750a5660fd347406fd4af1905e858c07cd6355a0ed34740161cb9c903e858c01bf09ea811d34740ce21043f05e858c0266a0eb512d347400452071e04e858c0cbfe2f8d15d34740
  bbox:
  - -99.6256328
  - 47.6488715
  - -99.6252312
  - 47.6491686
publishable: false
---

# 77001037 — Wells County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1895 two-story+attic+raised basement brick courthouse approx 56x74ft, battered fieldstone foundation, water table/string course, multiple hipped/gabled roof volumes, NW facade gable with Wells Co Courthouse 1895 legend and five 4-light windows, west hipped dormer half-timbered, segmental-arch windows with hood molds, paired paneled chimneys SW/NE joined by corbeled parapet gables, semicircular stair turret facade with white boarding/conical roof, entry arches. Photo viewed.

Chosen GERS `04c1109f-fb6a-4246-989b-b2f17bfc1e6b` v2, score 28.9, dist 11.1m,
area 585.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive: nearest footprint 11.1m score 28.9, rotated outline fits facade width+additions; held.
Status: held pending judge. Held: assumptive nearest <=25m; footprint larger than 56x74ft (additions), held.
Anchor = footprint ring vertex-mean (-99.6253789, 47.648981), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.6m, total 13.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Floating chimneys replaced by paired paneled chimneys on both side elevations joined by corbeled parapet gables; facade gable with legend panel and five 4-light windows added, hood-mold banding over the segmental-arch rows, white-boarded stair turret section, and arched entry. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
