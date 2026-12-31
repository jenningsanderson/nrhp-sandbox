---
nrhp_ref: '76000390'
name: Calhoun County Courthouse
state: arkansas
county: calhoun
city: Hampton
address: Courthouse Sq.
gers_id: d9df94c2-a376-4a37-893d-a73dbe42f321
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.4721901625
lat: 33.5376052125
eave_height_m: 8.0
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000390.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000390.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000390
sculpt: sculpt.py
anchor:
  lon: -92.4721901625
  lat: 33.5376052125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000be2b27463b1e57c03f694d98d5c44040ff03ac553b1e57c0a19dd32cd0c44040a21eec5e381e57c05aa95615d0c44040c598aa6a381e57c0d3eb600eccc44040b433f1b3361e57c0f1321e00ccc440404ff8b6aa361e57c0d10d034ccfc4404037401f1b371e57c0250c5e4fcfc4404002898109371e57c0fe79bf76d5c44040be2b27463b1e57c03f694d98d5c44040
  bbox:
  - -92.4723715
  - 33.5374756
  - -92.4720866
  - 33.5377684
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000390 — Calhoun County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

1909 two-story brick Calhoun County Courthouse, cut-stone trim/water table, rusticated brick foundation, rectangular central wing flanked by projections, hipped pressed-metal/clay-tile roofs, north facade three sections: central double entry stone arch/semicircular transom, arched first-floor windows keystones, paired rectangular second-floor windows with transoms, denticulated cornice, central gable dormer, west 2.5-story tower low hipped roof, NE clock tower pyramidal cupola paired arched openings four-faced clock, west two-story gabled entry bay. Section 7 read, photos viewed (Photos PDF placeholder).

## Match decision

Chosen GERS `d9df94c2-a376-4a37-893d-a73dbe42f321` v4, score 90.0, dist 0.0 m,
area 564.6 m², sources Microsoft ML Buildings.
score 90.0 point-in-footprint, dist 0.0m, area 564.6m2, margin 90; outline main north block + south-east wing/addition. Identity confident; south wing modelled lower as addition.
Anchor = footprint ring vertex-mean (-92.4721901625, 33.5376052125), never the NRHP point
(-92.47219370999994, 33.53762637500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0°, v=u+90°), roof/tower massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/awnings/porch/chimneys/dormers/signage discs as documented; lettering not modelled (Stage 3).

Heights eave 8.0 m / total 17.5 m from nomination form and photo proportion.
Palette wall [0.5, 0.26, 0.2, 1], roof [0.32, 0.3, 0.3, 1], accent [0.82, 0.78, 0.68, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos in Text PDF were sufficient (Photos PDF is a placeholder image, not digitized photos).

## Judge reviews

# Judge — 76000390 Calhoun County Courthouse (arkansas/calhoun)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: NE clock tower is squat and wide versus the tall, narrow three-and-a-half-storey tower with pyramidal cupola and four-faced clock in photos
footprintProblem: none

Brick two-storey courthouse mass, hipped roofs, arched first-floor windows, west gabled entry bay, secondary tower and south-east addition are present and footprint fits (point-in-footprint). But tower proportions dominate the real silhouette and are wrong here; central gable dormer, denticulated cornice, stone arch/keystones and clock faces are token or absent. Total height claim does not read in the render.

Regression/detail: window rhythm broadly regular; silhouette detail fails on clock tower/cupola (pyramid cap present, clock/paired arched openings not legible); no statue/spire confusion, dormer weak.
