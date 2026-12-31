---
nrhp_ref: '81000328'
name: U.S. Post Office
state: mississippi
county: lamar
city: Lumberton
address: 104 Heber Ladner Dr.
gers_id: 8d9abde8-127a-4cf5-960d-bbd7bccd1d17
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.4530602
lat: 31.0006635
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000328
sculpt: sculpt.py
anchor:
  lon: -89.4530602
  lat: 31.0006635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000265bb807fc5c56c07eb559ab2c003f407248b42eff5c56c06a66d24b31003f407ddcc886ff5c56c00cc62d8b2e003f4095771f91005d56c0f982161230003f40940156fd005d56c0a83407ad2c003f40e8a628f2ff5c56c091f870242b003f404750a15f005d56c098adabb827003f405b82e739fd5c56c0d67be01923003f40bad2d798fc5c56c0daf85d2228003f40265bb807fc5c56c07eb559ab2c003f40
  bbox:
  - -89.4531854
  - 31.0005356
  - -89.4528827
  - 31.0007522
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 50de7225-9a72-4edf-81de-a824a54d95b4
  judge_agent: ec423796-37a7-46fe-baf6-db8178557487
  fix_agent: e001030f-7980-43db-9c4b-50f44f0d1828
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000328 — U.S. Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1932 Colonial Revival post office: brick basement to limestone water table, one full story with limestone dentil frieze/cornice, brick parapet with balustrade panels, tile mansard mezzanine with 6/6 dormers, flat roof; street (SE) facade five bays window-window-door-window-window, limestone tetrastyle Corinthian portico with modillioned pediment, 12/12 windows with limestone lintels/keystones, brick quoins; NE/SW sides six bays, rear mailing vestibule/platform. Photos 1-2 viewed.

## Match decision

Chosen GERS `8d9abde8-127a-4cf5-960d-bbd7bccd1d17` v5, score 31.7, dist 8.3 m,
area 393.0 m², sources OpenStreetMap, Microsoft ML Buildings. REASSIGNED: reject nearest 157.0m2 sliver (32.9, 7.1m, 6.4m wide) as too small for five-bay front/six-bay sides; choose 393.0m2 footprint (31.7, 8.3m, 17.9x26.7m) on size/plan convergence. Score below 34, identity flagged assumptive.
Anchor = footprint ring vertex-mean (-89.4530602, 31.0006635), never the NRHP point
(-89.45323359799994, 31.000619375000042).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.9×26.7 m frame (u at -114°,
   front at +v unless noted in sculpt.py), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 6.2 m / total 9.2 m from nomination/photo
proportion. Held/identity flags: reassigned from nearest candidate; score 31.7 below 34 threshold. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Shallow steep tile mansard band (6.65-8.55 m) set behind a brick parapet with limestone coping and balustrade panels, enlarged flat roof field; dormers corrected to 4 front / 5 NE / 4 SW; pyramid replaced by triangular pediment; lengthened granite steps (7); quoins and limestone lintels/keystones added; block trimmed to 16.4x24.4 m inside the irregular footprint and rear vestibule shortened. Regression/detail: 5-bay front and 6-bay sides retained, openings regular. Identity still reassigned/assumptive (score 31.7) - rematch verification against rejected sliver still flagged, footprint not changed (no index edit).

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — U.S. Post Office (81000328)

Independent judge (did not sculpt this model). Re-read nomination Section 7 / README substitute evidence where not digitized, viewed nomination photos, viewed rounds/render.png, and re-rendered candidate.gltf (= rounds/stage-3.gltf) at azimuths 0/90/180/270 with pipeline/render_gltf_png.py geometry. Painter-sort diagonal/X artefacts of that renderer and its untextured wall colour were not penalised; wall palette was judged from sculpt.py WALL/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3.5
- Features: 3
- Materials/colour: 3.5
- Footprint fit: 2.5

Final scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
footprintProblem: assumptive

Largest discrepancy: The tile mansard mezzanine is a tall, near-pyramidal hip roof dominating the building; in the photos it is a shallow mansard behind a brick parapet with limestone balustrade panels, under a flat roof.

## Evidence comparison

Section 7: five-bay street facade (window-window-door-window-window), six-bay NE/SW sides, tetrastyle Corinthian portico, dentil frieze/cornice, parapet balustrades, 6/6 dormers (five NE, four SW), rear mailing vestibule. Bay counts are right, but the model puts five dormers on the front and six on each side, the pediment is a pyramid, quoins/lintels/keystones and balustrade panels are absent, and the granite entry steps are far too short. Brick/tile/limestone palette is correct. Identity was reassigned from the nearest 157 m2 sliver to this 393 m2 footprint on size convergence (score 31.7, below threshold), and the 17.9x26.7 m rectangle overfills the irregular outline, with portico/vestibule extending beyond it (model extents 32.3x27.4 m).

## Specific fix instructions

1. Lower and steepen only the mansard band, restore the brick parapet with balustrade panels in front of it, and enlarge the flat roof field.
2. Correct dormer counts per facade (front per photo, five NE / four SW), replace the pyramid with a triangular modillioned pediment, lengthen the granite steps, and add quoins and limestone lintels/keystones.
3. Re-verify the reassigned footprint against the rejected sliver and trim the rectangle to the actual outline before any re-judge.

## Regression / detail pass

Openings are regular and bay rhythm is documented, but dormer regularity was over-applied to every facade; silhouette fails at the roof/parapet and pediment, the two most identifying features.
Below pass bar (mean >= 3.5, no category < 3, footprint fit >= 3); ship with this quality note and iterate on the largest discrepancy first.

## Independent re-judge — stage 5 (2026-12-31)

Independent re-judge (did not sculpt, judge, or fix this model). Rendered `rounds/stage-5.gltf` at azimuths 0/90/180/270 (plus az45 against stage-3 for regression; candidate.gltf verified identical to stage-5), compared against nomination Section 7 / README substitute evidence where not digitized and nomination photos in nps-cache. Painter-sort diagonal/X artefacts of the renderer were not penalised; materials judged from sculpt.py palette/texture. Scores are massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Reassigned footprint identity remains unverified against the rejected sliver (score 31.7); mansard/parapet/dormer/pediment fixes read, but the flat roof field and dormer rows still dominate the shallow mansard in the photos.
footprintProblem: unsure-match

Regression/detail pass: Stage-5 vs stage-3: dormer counts, triangular pediment, quoins/lintels and longer steps are evidenced improvements, no window-regularity regression; silhouette detail (parapet balustrade, mansard band) improved but not yet photo-faithful.
