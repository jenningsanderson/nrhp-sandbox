---
nrhp_ref: '83002378'
name: Lemmon Hardware Store
state: idaho
county: lincoln
city: Richfield
address: Main St. and Nez Perce Ave.
gers_id: 9f9cacfd-0b74-4d81-b5c2-4b18024ef596
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.15317250000001
lat: 43.049515775
eave_height_m: 4.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002378.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002378.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002378
sculpt: sculpt.py
anchor:
  lon: -114.15317250000001
  lat: 43.049515775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b5a107e3cc895cc043458b225a864540debe5829ce895cc03d409c2c5a8645400e710745ce895cc05e5dbaee52864540e553b6fecc895cc0d0a2d2e352864540b5a107e3cc895cc043458b225a864540
  bbox:
  - -114.1532147
  - 43.0494046
  - -114.1531303
  - 43.0496269
footprint_problem: wrong-shape
publishable: false
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002378 — Lemmon Hardware Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged HELD), `stage-5.gltf`
(judge fix round, = candidate). No stage-4 (judge gate scores stage 3).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story flat-roofed store, original stone portion approx 26x50 ft with lower cinder-block rear addition; false front wraps to false side walls with two step-downs; large front display windows, translucent balcony windows above, small panes below, similar display at extreme left of south wall, recessed centred entrance, stone sign panel, south sash window curved head with yellow-brick arch/quoins, red-brick chimney at second step-down, wooden cornice, 12 ft ceiling. Photo from southwest viewed.

## Match decision

Score 90/dist 0, footprint 24.4x6.3 m: length = stone store + rear addition, width narrower than documented 7.9 m - wrong-shape. Neighbouring merged candidate rejected. Chosen GERS `9f9cacfd-0b74-4d81-b5c2-4b18024ef596` v4, score 90.0, dist 0.0 m, area 154.7 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.153172500, 43.049515775), never the NRHP point (-114.15314243699999, 43.04946890600007).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u at 88.7 degrees, 24.4x6.3 m
   footprint envelope, roof/massing per nomination (see sculpt.py `massing`).
2. Openings/features: plain sash/shop/door/arch openings with documented
   counts, no X/star muntins (see `openings`).
3. Refinement: bands, piers/columns, chimneys, steps, dormers as documented
   (see `refinement`); lettering/signage not modelled.

Eave 4.4 m/false front 5.2 m; 12 ft ceiling documented.
Wall [0.24, 0.21, 0.19, 1], roof [0.36, 0.34, 0.32, 1], accent [0.08, 0.11, 0.14, 1], texture stone;
wall baseColorFactor set so colour reads without beige texture.
Gaps: Front taken at south end (u-); sign lettering not modelled. Mapillary not used.

## Stage 5 fix (after HELD stage-3 judge, mean 2.90, footprintProblem: wrong-shape)

False front raised, stone sign panel, wooden cornice/returns; false side walls two step-downs; tall red-brick chimney at second step-down; cinder addition shrunk/darkened/lowered with openings; south display retained. Cap: wrong-shape.

Ship everything, quality noted; verdict remains HELD until re-judge.

## Judge reviews

# Judge — 83002378 Lemmon Hardware Store (stage-3, independent)

Method: rendered `rounds/stage-3.gltf` in 4 rotations (0/90/180/270, depth-buffered), compared with nomination Section 7 text and Photos sheet in cache-tranche2-14, and README match record. No sculpt.py/README edited.

Assessment: Flat roof, recessed centred entrance, large display windows with transom/balcony row and dark stone walls read as the store; south arched sash present. But front parapet is low/plain, false side walls with two step-downs absent, wooden cornice/sign panel weak, chimney is a cream stub not red brick at second step-down, addition too long/tall and too pale. Footprint 24.4x6.3 m narrower than 26 ft stone portion (wrong-shape, capped).

Fix instructions: 1. Raise false front, wrap false side walls with two step-downs. 2. Add stone sign panel (no lettering needed) and wooden cornice. 3. Red-brick chimney at second step-down, taller. 4. Shrink/darken cinder-block rear addition, lower than stone portion; add south-wall display at extreme left if absent.

Scores: 3/3.5/2.5/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: False front/side step-downs and stone sign panel are missing; rear cinder-block addition is an oversized cream block.
footprintProblem: wrong-shape

Final scores: 3/3.5/3/2.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: False side-wall step-downs and red-brick chimney barely read; brown flat roofs/addition regress materials.
footprintProblem: wrong-shape
