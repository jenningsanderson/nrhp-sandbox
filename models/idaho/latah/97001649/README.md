---
nrhp_ref: '97001649'
name: Bank of Juliaetta
state: idaho
county: latah
city: Juliaetta
address: 301 Main St.
gers_id: 57c23a53-c0d7-40d2-b875-3cdad975e893
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.70700228333334
lat: 46.577947216666665
eave_height_m: 4.9
total_height_m: 5.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001649.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001649.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001649
sculpt: sculpt.py
anchor:
  lon: -116.70700228333334
  lat: 46.577947216666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ce2be8073f2d5dc074cd89e2fa494740dfd5bcf4402d5dc0c6f3be96fc494740b5988eef412d5dc0d97e8d7ffa4947409fd8f96d3e2d5dc0b10b5064f74947407b61d79b3d2d5dc092ec6c23f94947404bd702313f2d5dc0fdf84b8bfa494740ce2be8073f2d5dc074cd89e2fa494740
  bbox:
  - -116.7071494
  - 46.5778623
  - -116.7068853
  - 46.5780209
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001649 — Bank of Juliaetta

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story red pressed-brick commercial bank, rectangular, inset angled entry at juncture of south/east elevations (southeast corner), east Main elevation three bays two large fixed windows with transoms between raised brick pilasters concrete capitals/sills, south 3rd elevation four bays non-uniform windows as sidewalk rises, wide concrete belt course above openings, brick frieze corbeled brackets/pilaster continuations, pressed-metal cornice wide eaves/modillions, plain brick parapet concrete cap, flat tar/gravel roof, north unadorned, small 1946 concrete-block rear west addition with door at west end of south elevation. Photos from east, northeast, southeast, south.

## Match decision

Point-in-footprint score 90 at NW corner 3rd/Main; outline includes main bank plus rear addition/neighbouring mass, one-of-several; bank modelled as main block, addition lower west. Chosen 57c23a53-c0d7-40d2-b875-3cdad975e893 v4 score 90.0, dist 0.0 m,
area 151.4 m2. Anchor = footprint ring vertex-mean (-116.70700228333334, 46.577947216666665),
never the NRHP point (-116.70708487999997, 46.57794411900005).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -33 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 4.9 m / total 5.55 m from nomination form, documented dimensions
and photo proportion. Wall [0.52, 0.24, 0.18, 1], roof [0.4, 0.38, 0.36, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

Inset angled southeast corner entry with proud diagonal door, transom and steps; plain parapeted flat roof with pressed-metal cornice/modillions and concrete belt course; transomed fixed windows between capped pilasters; rear addition demoted and windowed. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.56, 0.26, 0.19, 1], roof [0.36, 0.34, 0.33, 1], accent [0.10, 0.14, 0.18, 1], texture brick; eave 4.9 m / total 5.55 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — stage-3 — 97001649 Bank of Juliaetta

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3
- openings/bays: 3
- features: 2.5
- materials/color: 2.5
- footprint fit: 2.5
- mean: 2.70

## Verdict
HELD

## Largest discrepancy
Inset angled southeast corner entry missing and red tile-textured flat roof replaces parapet/pressed-metal cornice; oversized dark glazing vs transomed fixed windows between pilasters.

## footprintProblem
one-of-several

One-story brick bank block, belt courses and lower rear addition present; outline includes neighbouring mass.

## Independent re-judge (stage-5 candidate)

Inset angled entry, parapeted plain roof, pressed-metal cornice/modillions, belt course and transomed windows between pilasters landed; corner void is a regression and one-of-several is not a cap but scores are below the bar.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Angled corner entry leaves a hollow/void read at the southeast corner and rear addition openings are sunk/blank
footprintProblem: one-of-several
