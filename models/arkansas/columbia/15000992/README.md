---
nrhp_ref: '15000992'
name: Overstreet Hall
state: arkansas
county: columbia
city: Magnolia
address: NW. of jct. of E. University & N. Jackson Sts.
gers_id: 3297260f-b241-40a4-b983-890ccfc1f3eb
overture_version: 1
status: finished
held_reason: null
lon: -93.23616962
lat: 33.28961391
eave_height_m: 11.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000992.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000992.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000992
sculpt: sculpt.py
anchor:
  lon: -93.23616962
  lat: 33.28961391
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e00000065726a67184f57c0abb6f6990ea54040949ae216184f57c0c65b9d5214a54040b6a970ba1b4f57c03d5eedcd14a54040392c68b51b4f57c0d1bb671316a54040cd8646c11d4f57c02416e75e16a54040503750e01d4f57c06c6cc03115a540409505b8c5214f57c09070b5a915a5404066dd3f16224f57c0f87b181010a54040665309aa214f57c016c3d50110a5404073f38de81e4f57c0e0af13a80fa54040975643e21e4f57c0c326d7b90ea54040a46c91b41b4f57c01ca0ea460ea54040ec32fca71b4f57c0463305210fa5404065726a67184f57c0abb6f6990ea54040
  bbox:
  - -93.2364555
  - 33.2894982
  - -93.2358453
  - 33.2897452
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000992 — Overstreet Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; embedded nomination photos viewed where present)

Overstreet Hall, SAU administration: three floors + attic, red brick on raised brick foundation/stone watertable, symmetrical south front, full-height gable portico on six unfluted Doric columns sheltering central five bays, OVERSTREET frieze (lettering not modelled), dentils, 17 bays upper floors, 8+8 first floor, fanlight double-door entry, four gable dormers, hipped asphalt roof front, rear auditorium/theatre low gable/flat roofs, 7-bay sides. Section 7 + embedded photos viewed. Photos PDF in cache is an invalid placeholder for this tranche;
evidence is the Text PDF (Section 7 + embedded photo pages). Mapillary not used.

## Match decision

Score 115.0 point-in-footprint, name-sim 1.00 'Overstreet Hall', area 1159.4m2, margin 86.3 over Harton Theatre. Definite.
Chosen GERS `3297260f-b241-40a4-b983-890ccfc1f3eb` v1, area 1159.4 m².
Anchor = footprint ring vertex-mean (-93.23616962, 33.28961391), never the NRHP point
(-93.23610480899998, 33.28963635000002). Frame u at 0°, 56.8×27.3 m footprint bbox
(centre offset u1.79/v0.86 m from anchor, folded into frame transform).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows, porch/portico/dormers as documented.
3. Refinement: bands/cornices, chimneys, columns, steps, signage band
   (lettering not modelled) as documented.

Heights eave 11.0 m / total 14.6 m from storey count and photo
proportion. Palette wall [0.55, 0.3, 0.24, 1] roof [0.3, 0.3, 0.32, 1] accent [0.16, 0.2, 0.26, 1],
texture brick. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge — 15000992 Overstreet Hall

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: side-elevation windows are placed on bbox side planes and float beyond the front block/rear auditorium junction
footprintProblem: none

Identity: definite: score 115 point-in-footprint, name-sim 1.00, 3297260f-b241-40a4-b983-890ccfc1f3eb.

Critique: Three-storey red-brick massing, six-column full-height gable portico, 17-bay upper south front, fanlight disc, four dormers, frieze band and lower rear block are convincing and name-matched. First-floor/side rhythm is regular. Regression/detail: dormer count and portico silhouette correct, no statue/spire error, OVERSTREET lettering honestly omitted rather than faked.
