---
nrhp_ref: '78002239'
name: Kingfisher Post Office
state: oklahoma
county: kingfisher
city: Kingfisher
address: Main and Robberts Sts.
gers_id: 1afd845f-8495-4c04-956d-7aaad1a4a61b
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; below judge pass bar (mean 3.1, verdict HELD); ships with quality
  noted, iteration continues; identity_held: assumptive nearest-footprint match below
  score 34; awaiting judge'
lon: -97.932994
lat: 35.864411
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002239.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002239.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002239
sculpt: sculpt.py
anchor:
  lon: -97.932994
  lat: 35.864411
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000078d0ecbab77b58c009a87004a9ee414078d0ecbab77b58c072a59e05a1ee414027de019eb47b58c072a59e05a1ee414027de019eb47b58c009a87004a9ee414078d0ecbab77b58c009a87004a9ee4140
  bbox:
  - -97.933089
  - 35.864289
  - -97.932899
  - 35.864533
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; below judge pass bar (mean 3.1, verdict HELD); ships
    with quality noted, iteration continues; identity_held: assumptive nearest-footprint
    match below score 34; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002239 — Kingfisher Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): documented broad projecting front sections + central entrance projection carrying the arches (flat-facade openings removed), massive pilasters/capitals and cornice brackets, reduced roof mass/overhang, regular tall-lower/small-upper side windows; addressing judge largest discrepancy (absent projecting sections, flat facade, oversized roof). Oversized/identity_held footprint unchanged.
Status held: identity_held: assumptive nearest-footprint match below score 34; awaiting re-judge after stage-5 fix. No new judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1913 buff-stucco post office, fronting east on Main, 80x46ft in nomination, raised full basement, red-tile overhanging hipped roof on massive cornice brackets, broad projecting front sections, central classic entrance divided by four three-quarter pilasters with modified Ionic capitals, tall arched front windows, mezzanine small upper windows, simulated keystones, plain rear with box shelter over loading platform. Photos viewed: front/side snow view.

## Match decision

Chosen GERS `1afd845f-8495-4c04-956d-7aaad1a4a61b` v2, score 33.4, dist 6.6 m,
area 462.3 m², sources OpenStreetMap, Microsoft ML Buildings. score 33.4, dist 6.6m, area 462.3m2, margin 33.4 over next (318m away); below 34 so assumptive nearest<=25m, identity_held. Footprint 27.0m N-S x 17.1m E-W vs nomination 80x46ft (24.4x14.0m): larger, likely projecting sections/loading included; flagged.
Anchor = footprint ring vertex-mean (-97.93299400, 35.86441100), never the NRHP point
(-97.93316238899996, 35.86431462200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.0×17.1 m block on footprint axes
   (u at 90°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, parapets, steps and
   documented features; lettering not modelled.

Eave 6.4m/total 9.0m from photo proportion (raised basement+high main floor+mezzanine, hipped tile roof); Overture height 7.79m noted, not used as total. Palette WALL [0.82, 0.74, 0.58, 1], ROOF [0.52, 0.24, 0.17, 1],
texture stucco. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 78002239 Kingfisher Post Office
Independent judge (separate from sculptor, tranche ok1-4). Evidence: cache-ok1-4 nomination Text Section 7 + photo-1 (front/side snow view); candidate.gltf rendered with pipeline/render_gltf_png.py.
Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: footprint/model is oversized vs nomination (27.0x17.1 m, 462 m2 vs documented 80x46 ft = 24.4x14.0 m, 342 m2) and the broad projecting front sections are absent, leaving a flat facade under an oversized hipped roof.
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Hipped red-tile roof, raised basement, steps and chimney are present and buff stucco/red tile palette is right, but roof mass/overhang dominates the photo proportions. Central arched entry, flanking tall arched windows, mezzanine windows and basement windows are coded, yet side elevation in render is sparse vs photo's regular tall lower + small upper windows, and pilasters/brackets read thin rather than massive Ionic-capital pilasters and cornice brackets. Identity is also assumptive (score 33.4, identity_held in README), compounding the size mismatch — rematch/verify footprint before enlarging detail.
Regression/detail check: window shapes regular (arched front, rectangular mezzanine), no irregular overlap; silhouette chimney present, no spurious dormers/spire/signage; brackets present on three sides but underscaled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/4/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint/model oversized vs nomination (27.0x17.1 m/462 m2 vs 80x46 ft/342 m2, identity_held); hipped roof mass still dominates flat-ish facade
footprintProblem: too-big
Re-judge (separate): stage-5 render vs cached NPS photo/Section 7 (cache-ok1-4). Projecting front sections, pilasters, brackets and side windows improved. Regression vs stage-3: arched/mezzanine windows regular, chimney kept, no spurious dormers/signage.
