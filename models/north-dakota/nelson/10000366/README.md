---
nrhp_ref: '10000366'
name: Old Settler's Pavilion
state: north-dakota
county: Nelson
city: Pekin
address: 63 Pavilion Rd
gers_id: 1b7b8ae9-fe63-4a8c-9e40-1d26601e63a7
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Chamfered corners,
  double-hip veranda, denser clerestory and SE ramp improved; roof still reads as plain slabs and identity
  is held reassignment.
lon: -98.3554873875
lat: 47.8703475
eave_height_m: 3.6
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000366.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000366.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000366
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Chamfered corners,
    double-hip veranda, denser clerestory and SE ramp improved; roof still reads as plain slabs and identity
    is held reassignment.
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -98.3554873875
  lat: 47.8703475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b8c777cebb9658c03ad5100b6bef4740e0f599b3be9658c0278cc11e6eef4740aa0ab20ac09658c00feeceda6def47406049a8cfc49658c0f03504c765ef47404ef5bfb7c49658c00822e6ed63ef474026c79dd2c19658c01c6b35da60ef474062fc8fa7c09658c0396a3b5c61ef4740761d05e3bb9658c05922067069ef4740b8c777cebb9658c03ad5100b6bef4740
  bbox:
  - -98.3557624
  - 47.8701432
  - -98.3552128
  - 47.8705481
publishable: false
---

# 10000366 — Old Settler's Pavilion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

Stucco walls, concrete foundation, standing-seam metal roof; taller central ballroom 57ft9in x 116ft10in; 80 clerestory fixed windows around raised roof; lower enclosed veranda with 28 large operating windows and double-hip roof; chamfered roof corners with a door at each corner; door middle of each side; stage SW end, fireplace NE end; dance floor 55x110ft; SE ADA ramp 2006. Photos PDF not digitized; Text PDF read 2026-12-30.

Chosen GERS `1b7b8ae9-fe63-4a8c-9e40-1d26601e63a7` v2, score 0.0, dist 200.1m,
area 1033.6m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: held reassignment: 1033.6m2 chamfered footprint vs nomination overall 23.0x42.9m (c.986m2); nearest candidates at NRHP point are small park buildings, rejected.
Status: held — held: reassignment: NRHP point offset ~200m in Stump Lake Park; chosen footprint area/shape/chamfered corners converge with nomination 75ft6in x 140ft7in, identity assumptive.
Anchor = footprint ring vertex-mean (-98.3554873875, 47.8703475), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 3.6m, total 8.1m. Veranda eave 3.6m, raised ballroom roof total 8.1m (Overture height 8.096m).
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30; candidate = `rounds/stage-5.gltf`, rendered vs nomination text): chamfered corner faces with a door at each corner, two-tier double-hip veranda roof, clerestory count raised to 60 regular windows (toward documented 80; veranda row remains the documented 28), stepped SE ADA ramp with rails, ridge cap. Regression check: clerestory/veranda rows kept regular and evenly spaced. Awaiting independent re-judge.
