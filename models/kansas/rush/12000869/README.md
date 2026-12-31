---
nrhp_ref: '12000869'
name: Miller Farmstead
state: kansas
county: rush
city: La Crosse
address: 2913 KS 4
gers_id: cfe7fd9b-0102-49f5-a6f2-63dbeaf07d69
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.2325269
lat: 38.5385269
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000869.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000869.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000869
sculpt: sculpt.py
anchor:
  lon: -99.2325269
  lat: 38.5385269
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000093a1cfecdfce58c06744696ff0444340f771d98de3ce58c049cf9959f0444340c7d63384e3ce58c0c33fb676ec44434064062ae3dfce58c0e0b4858cec44434093a1cfecdfce58c06744696ff0444340
  bbox:
  - -99.2326388
  - 38.5384663
  - -99.232415
  - 38.5385875
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000869 — Miller Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: judge scores 4/3/3/3/3 = 3.2 HELD; largest discrepancy limestone centre indistinguishable from vinyl additions, south-only openings. Stage-5 fix applied; awaiting independent re-judge (Final scores in JUDGE.md).

## Evidence (Section 7 read; photos viewed)

Miller Farmstead (19 resources, 1881-1970); modelled resource is the house (resource 5, non-contributing due vinyl): 1881 two-story limestone section 28x36 ft with 2/2 wood windows and '1881 MILLER' date stone, c.1900-03 two-story wood-frame west addition 24.5x30 ft, 1885 east kitchen 10x15.5 ft + 1963 13x10 ft east addition, all additions vinyl-clad. Photo 2 (south elevation) viewed: twin south front gables (west addition left, stone section centre with 'M' in gable), low porch across west/centre, one-story east wing with shallow roof, two chimneys. Other farmstead buildings not modelled. Mapillary not used — NPS text/photos were sufficient. Where the Photos PDF returned a placeholder PNG, photos embedded in the Text PDF were rendered and viewed.

## Match decision

Chosen GERS `cfe7fd9b-0102-49f5-a6f2-63dbeaf07d69` v4, score 19.9, dist 20.1 m, area 254.1 m², sources Microsoft ML Buildings. identity_held / assumptive nearest: score 19.9, dist 20.1 m, area 254.1 m2, margin 19.9 over next candidate. 19.5x13.4 m envelope fits house-with-additions extent in Photo 2; rejected 137.3 m2 NW footprint (fits 38x33 ft horse barn + lean-to), 81.7 m2 N (first barn scale), 325.5 m2 NW (42x80 ft machine shed). NRHP point lies S of house in yard/drive. Complex: only house modelled.
Anchor = footprint ring vertex-mean (-99.2325269, 38.5385269), never the NRHP point (-99.23273519899999, 38.538302411000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.9°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/awnings as documented; lettering not modelled.
5. Stage-5 fix (judge 4/3/3/3/3): 1881 limestone centre block + gable in pale stone trim with horizontal coursing lines on south/north faces, distinct from white vinyl-clad additions (wall palette lightened to [0.93,0.92,0.89] clapboard). Side/rear openings added beyond south front: west-addition north windows both floors + north door, east-wing north windows (centre north and east/west already modelled). Identity remains assumptive/complex; other 18 farmstead resources still unmodelled. Regression check: south-front rhythm, porch, chimneys, date-stone/M plaque unchanged.

Twin south-gabled two-story blocks (west addition + limestone centre) + one-story east wing, south porch, chimneys, gable plaque/date-stone bands. Heights from photo proportion (2 stories + steep gables); Overture ML height 2.87 m rejected as implausibly low for two-story house. Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 12000869 Miller Farmstead (house)

Independent judge (not sculptor). Evidence: nomination Section 7 + photos from sculptor cache (cache-ks2-3 / cache-ks2-9), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette check. Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: 1881 limestone centre section is indistinguishable from vinyl-clad additions (single clapboard palette) and openings are modelled on the south front only; identity is assumptive and 18 other farmstead resources are unmodelled
footprintProblem: complex

Critique: Twin south front gables, low porch across west/centre, one-story east wing and two chimneys match Photo 2 well. South openings regular, date-stone band present (lettering correctly not modelled, 'M' gable plaque only suggested). Materials fail the key contrast: limestone centre vs vinyl additions. Footprint envelope fits house-with-additions but match score 19.9/20.1 m is assumptive within a 19-resource complex. Fix: stone texture/colour centre block, add side/rear openings per text.

Regression/detail check: window regularity and bay rhythm checked against photos; silhouette details (chimneys, dormers, porch/tower/hoods, signage/lettering not modelled) checked — see critique. No complexity added without evidence noted beyond items flagged above.

## Re-judge stage-5 (independent, not sculptor/fixer)
Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: assumptive identity within 19-resource farmstead complex (score 19.9, 20.1 m; 18 resources unmodelled) and side/rear openings are inferred rhythm, not documented per-elevation
footprintProblem: complex
Stage-5 check vs stage-3 render/code: 1881 limestone centre now distinct pale stone with coursing vs white vinyl additions, and side/rear openings added — materials raised 3->4. Coursing only on S/N faces, date-stone band is trim-on-trim and illegible, 'M' plaque only. Twin gables/porch/east wing/chimneys retained, windows regular, no complexity-without-evidence beyond flagged rear rhythm. Below pass bar on identity/openings.
