---
nrhp_ref: '83002365'
name: Darrah House and Water Tank House
state: idaho
county: lincoln
city: Shoshone
address: NE of Shoshone
gers_id: 8985bc1a-809d-44f3-a246-d5635f0bd527
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.3598087
lat: 42.981917425
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002365.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002365.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002365
sculpt: sculpt.py
anchor:
  lon: -114.3598087
  lat: 42.981917425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a323b9fc07975cc04074f7efb07d45406179461108975cc0ad1cb51dae7d4540d9846a3906975cc054eb5800ae7d45401b2fdd2406975cc07c0272d3b07d4540a323b9fc07975cc04074f7efb07d4540
  bbox:
  - -114.3598674
  - 42.9818726
  - -114.35975
  - 42.9819622
footprint_problem: one-of-several
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002365 — Darrah House and Water Tank House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged HELD), `stage-5.gltf`
(judge fix round, = candidate). No stage-4 (judge gate scores stage 3).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

House one-and-half story approx 29 ft square, shingled truncated pyramidal roof, close enclosed eaves, narrow rear dormer with hipped roof; coursed-rubble walls; doors centred front/rear flanked by symmetrically-set windows, side walls two windows toward corners, double-hung sash, railroad-tie lintels. Water tank house 15 ft diameter/20 ft tall about 100 yards east - separate structure, not in this footprint. Photos of house and tank viewed.

## Match decision

Nearest 8.2 m, 9.5x9.2 m vs documented 8.8 m square - defensible assumptive; distant candidates rejected. Tank house not modelled (one-of-several). Chosen GERS `8985bc1a-809d-44f3-a246-d5635f0bd527` v4, score 31.8, dist 8.2 m, area 87.4 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.359808700, 42.981917425), never the NRHP point (-114.35972143999999, 42.98202985700004).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u at 87.6 degrees, 9.5x9.2 m
   footprint envelope, roof/massing per nomination (see sculpt.py `massing`).
2. Openings/features: plain sash/shop/door/arch openings with documented
   counts, no X/star muntins (see `openings`).
3. Refinement: bands, piers/columns, chimneys, steps, dormers as documented
   (see `refinement`); lettering/signage not modelled.

Eave 3.6 m/total 6.2 m, 1.5-story pyramidal form from photo; 29 ft square documented.
Wall [0.24, 0.21, 0.19, 1], roof [0.34, 0.3, 0.26, 1], accent [0.08, 0.11, 0.14, 1], texture stone;
wall baseColorFactor set so colour reads without beige texture.
Gaps: Dormer placed on rear slope; tank house/windmill not modelled. Mapillary not used.

## Stage 5 fix (after HELD stage-3 judge, mean 3.20, footprintProblem: one-of-several)

Rear dormer projecting clear of rear slope, hipped cap, window; truncated pyramid small square cap; eave toned; dark railroad-tie lintels. Tank house unmodelled one-of-several; cap stands.

Ship everything, quality noted; verdict remains HELD until re-judge.

## Judge reviews

# Judge — 83002365 Darrah House and Water Tank House (stage-3, independent)

Method: rendered `rounds/stage-3.gltf` in 4 rotations (0/90/180/270, depth-buffered), compared with nomination Section 7 text and Photos sheet in cache-tranche2-14, and README match record. No sculpt.py/README edited.

Assessment: Square 29 ft house, centred front/rear doors flanked by plain double-hung sash, side windows toward corners, and dark coursed-rubble colour are good; footprint 9.5x9.2 m fits documented square, so one-of-several (tank house 100 yd east unmodelled) does not itself block. Roof reads long-ridge hip not truncated pyramid, eave band is over-bright, railroad-tie lintels absent, dormer missing.

Fix instructions: 1. Build a real narrow rear dormer projecting from the rear slope with hipped cap and window, sized from photo. 2. Make roof a truncated pyramid. 3. Tone eave trim down, add dark timber lintels. 4. Note tank house remains unmodelled one-of-several; do not invent it in this footprint.

Scores: 3/4/2/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Documented narrow rear dormer with hipped roof is buried as a tiny roof triangle and effectively missing.
footprintProblem: one-of-several

Final scores: 3/4/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Roof remains a long-ridge hip rather than truncated pyramid and the rear dormer is undersized; tank house unmodelled.
footprintProblem: one-of-several
