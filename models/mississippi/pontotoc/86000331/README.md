---
nrhp_ref: '86000331'
name: Lochinvar
state: mississippi
county: pontotoc
city: Pontotoc
address: MS 15 S of Pontotoc
gers_id: a6c0402c-925c-4027-bf76-10a02ae25cc8
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.006243
lat: 34.2155798
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000331
sculpt: sculpt.py
anchor:
  lon: -89.006243
  lat: 34.2155798
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006b48dc63694056c0296e26f0981b41400d912e91664056c0377007ea941b4140018aecde654056c0d705723f961b41403d772744654056c0ef33d362951b4140e4a48ba8644056c0e99e758d961b4140c0b40309654056c0d619df17971b414008da2e7e644056c0b814a122981b4140a27e17b6664056c0c240214c9b1b4140b3171b04674056c0460bd0b69a1b414095cdc1d8674056c0bcf37ae69b1b41406b48dc63694056c0296e26f0981b4140
  bbox:
  - -89.0064325
  - 34.215482
  - -89.0061336
  - 34.2156952
publishable: false
footprint_problem: too-big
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

# 86000331 — Lochinvar

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Two-and-one-half-story five-bay by four-bay wood-frame Greek Revival block, lapped siding, transverse jerkinhead roof (cement-asbestos shingles), central two-story projecting entry portico with pediment and four Doric columns on east facade, double doors with sidelights/transom and second-floor balcony doors, 6/6 shuttered windows, one-story porches wrapping south/west, enclosed north porch, stuccoed brick chimneys, removed octagonal cupola (not modelled). Photos 1-3 exterior viewed.

## Match decision

Chosen GERS `a6c0402c-925c-4027-bf76-10a02ae25cc8` v4, score 37.3, dist 2.7 m,
area 347.3 m², sources Microsoft ML Buildings. Score 37.3 dist 2.7m, only candidate within 74m, margin 37.3; 347.3m2 footprint includes porches/portico, modelled block+porches inside extents. Front faces NE (east-ish) per footprint axis.
Anchor = footprint ring vertex-mean (-89.0062430, 34.2155798), never the NRHP point
(-89.00618436099995, 34.21564910500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24×16 m frame (u at -44°,
   front at +v unless noted in sculpt.py), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 7.6 m / total 10.8 m from nomination/photo
proportion. Held/identity flags: porch-inclusive footprint; cupola removed - not modelled. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Block shrunk to 16x10 m five-by-four-bay proportions inside the porch-inclusive footprint; porches rebuilt as south (+u) and west (-v) wrap only plus enclosed north (-u) porch with windows - east/front and generic side porches removed; true jerkinhead modelled (hexagonal slopes, clipped gable ends, clip slopes) replacing full hip; triangular portico pediment, heavier Doric columns (r 0.32) and front shutters added. Regression/detail: bay counts/regularity retained; removed cupola still omitted.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Lochinvar (86000331)

Independent judge (did not sculpt this model). Re-read nomination Section 7 / README substitute evidence where not digitized, viewed nomination photos, viewed rounds/render.png, and re-rendered candidate.gltf (= rounds/stage-3.gltf) at azimuths 0/90/180/270 with pipeline/render_gltf_png.py geometry. Painter-sort diagonal/X artefacts of that renderer and its untextured wall colour were not penalised; wall palette was judged from sculpt.py WALL/TEXTURE.

## Scores (each /5)

- Massing/roof: 2.5
- Openings/bays: 3.5
- Features: 2.5
- Materials/colour: 3.5
- Footprint fit: 2.5

Final scores: 2.5/3.5/2.5/3.5/2.5 = 2.90
Verdict: HELD
footprintProblem: too-big

Largest discrepancy: The house is oversized (20x13 m block, 28.4x28.2 m extents from a porch-inclusive 347.3 m2 footprint) with porches on both sides and the rear, where Section 7 gives one-story porches wrapping south/west and an enclosed north porch.

## Evidence comparison

Section 7 and Photos 1-3: two-and-one-half-story five-bay by four-bay wood-frame Greek Revival block, lapped siding, transverse jerkinhead roof, central two-story projecting portico with pediment and four Doric columns on the east facade, double doors with sidelights/transom, second-floor balcony doors, 6/6 shuttered windows, stuccoed brick chimneys, cupola removed (correctly omitted). Bay counts and regularity are the strength; the jerkinhead is approximated as a full hip, the portico pediment is a pyramid, shutters are absent, columns are thin, and porch placement is wrong on the north/east. White lapped siding/grey shingle palette is right.

## Specific fix instructions

1. Shrink the block to five-by-four-bay proportions inside the porch-inclusive footprint and rebuild porches as south/west wrap plus enclosed north porch only.
2. Model a true jerkinhead (clipped gables), triangular portico pediment, shutters and heavier Doric columns.

## Regression / detail pass

Window regularity and bay counts are correct; silhouette fails on roof form, porch wrap and overall scale.
Below pass bar (mean >= 3.5, no category < 3, footprint fit >= 3); ship with this quality note and iterate on the largest discrepancy first.

## Independent re-judge — stage 5 (2026-12-31)

Independent re-judge (did not sculpt, judge, or fix this model). Rendered `rounds/stage-5.gltf` at azimuths 0/90/180/270 (plus az45 against stage-3 for regression; candidate.gltf verified identical to stage-5), compared against nomination Section 7 / README substitute evidence where not digitized and nomination photos in nps-cache. Painter-sort diagonal/X artefacts of the renderer were not penalised; materials judged from sculpt.py palette/texture. Scores are massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Porch-inclusive 347.3 m2 footprint keeps the house oversize; jerkinhead, triangular portico pediment, heavier Doric columns, shutters and south/west wrap plus enclosed north porch now read, but porch roofs are thin slabs.
footprintProblem: too-big

Regression/detail pass: Stage-5 vs stage-3: wrong-side porches removed, bay counts/regularity retained, removed cupola correctly omitted; no regression.
