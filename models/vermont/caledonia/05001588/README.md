---
nrhp_ref: 05001588
name: District 6 School House
state: vermont
county: Caledonia
city: Lyndon
address: 73 Cemetery Circle
gers_id: 4433cfaf-a27b-4309-a3bb-46c1931ec0e5
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stage-5 fix lands:
  shuttered windows moved to both long sides, twin entrances alone in gable front, plaque panel, corner
  pilasters/gable returns, narrow ramp replacing full-width platform. Remaining: side count reads 3-4
  not five 6/6 (shutters merge into black blocks), plaque/rear windows render as X-marked panels, ramp
  is a triangular slab along the side, pilasters thick beige. Model at documented 27x37ft inside oversize
  L footprint.'
lon: -72.0117388
lat: 44.540910175
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001588.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001588.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001588
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stage-5 fix lands:
    shuttered windows moved to both long sides, twin entrances alone in gable front, plaque panel, corner
    pilasters/gable returns, narrow ramp replacing full-width platform. Remaining: side count reads 3-4
    not five 6/6 (shutters merge into black blocks), plaque/rear windows render as X-marked panels, ramp
    is a triangular slab along the side, pilasters thick beige. Model at documented 27x37ft inside oversize
    L footprint.'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: oversize/merged L footprint (17.8x9.4m bounding) exceeds documented 27x37ft plan; model
  rooted inside footprint at documented scale
sculpt: sculpt.py
anchor:
  lon: -72.0117388
  lat: 44.540910175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bb8674d3c10052c048156af23945464085d272fbc00052c01202a898394546403838c76fc00052c029aecf413c4546403ffb3669bf0052c09464c2d43b45464098a25c1abf0052c070e4cb553d45464092dfec20c00052c0042ed9c23d45464098b6c9f2bf0052c0d4bda9a33e454640cd6acbcac00052c009d16bfd3e454640bb8674d3c10052c048156af239454640
  bbox:
  - -72.0118302
  - 44.5408202
  - -72.011664
  - 44.5409848
publishable: false
---

# 05001588 — District 6 School House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1-story 2x5-bay wood-frame Greek Revival schoolhouse (1857), 27x37ft, clapboards, sheet-metal gable roof, concrete foundation, rear brick chimney (Section 7).
- Twin entrances in gable-front facade with corner pilasters and gable returns, plaque centred in gable; five 6/6 sash with single board shutters on each side.
- 2004 wheelchair ramp/porch at twin entrances. Photos show gable front and five-window sides.

## Match decision

confident (point-in-footprint, score 90). Chosen 4433cfaf-a27b-4309-a3bb-46c1931ec0e5 score 90.0, dist 0.0m,
area 103.6m2, Overture height 3.5783984661102295, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.0117388, 44.540910175), never the NRHP point [-72.01171740099994, 44.54093167600007].
Footprint problem: oversize/merged L footprint (17.8x9.4m bounding) exceeds documented 27x37ft plan; model rooted inside footprint at documented scale.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.6m/ridge 6.4m from 1 story + photos; Overture height 3.6m is eave-scale ML.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.6 (massing/roof 3.0,
openings/bays 1.5, features 2.5, materials/color
3.5, footprint fit 2.5). Largest discrepancy:
Openings are on the wrong elevations: five windows are placed on each gable end (overlapping the twin front doors) while both long sides are completely blank, against the documented/photographed five 6/6 shuttered windows on each side; the gable plaque is modelled as a window, shutters and gable returns are absent, and the ramp is a full-width platform. Model is at documented 27x37ft scale inside the oversize L footprint. Identity: confident (point-in-footprint, score 90). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Openings moved to the documented elevations: five 6/6 shuttered windows on each long side, twin entrances alone in the gable front, two windows in the rear gable; gable plaque modelled as a plaque panel (not a window); corner pilasters with capitals and gable returns added; full-width platform replaced by a door-width landing, a narrow sloped wheelchair ramp with rails along the front, and steps; chimney dark masonry; walls whitened with wall colour as baseColorFactor.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
