---
nrhp_ref: 11000191
name: Pelham Library and Memorial Building
state: new-hampshire
county: hillsborough
city: Pelham
address: 5 Main St
gers_id: 0964f8e2-dab1-4664-b3dc-233e35b2658a
overture_version: 2
status: finished
held_reason: null
lon: -71.32193434999999
lat: 42.733869150000004
eave_height_m: 5.5
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000191
sculpt: sculpt.py
anchor:
  lon: -71.32193434999999
  lat: 42.733869150000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005cd19cab9cd451c0d35cb8bdee5d4540119f854e99d451c06fcb91dfec5d45406589737998d451c0446e861bf05d4540b0bb8ad69bd451c0a8ffacf9f15d45405cd19cab9cd451c0d35cb8bdee5d4540
  bbox:
  - -71.3220624
  - 42.7337913
  - -71.3218063
  - 42.733947
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000191 — Pelham Library and Memorial Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

NPS Text (photos embedded, viewed): 1896 Classical Revival 1.5-story brick/granite, slate steeply-pitched hipped roof, footprint approx 35x53ft, 3x2 bays, symmetrical, pedimented gable dormer center facade + dormer each side, recessed arched entry leaded sidelights elliptical fanlight, dentillated cornice, brick quoins, rusticated granite raised foundation, white trim, brick chimney at west dormer ridge, east side entrance with bracketed hood.

## Match decision

confident point-in-footprint: score90 dist0 area206 (18x11.8m vs 53x35ft), next 20.8m neighbour rejected. Anchor = footprint ring vertex-mean (-71.32193434999999, 42.733869150000004), never the NRHP point [-71.32190909199994, 42.73384226300004].
Primary GERS `0964f8e2-dab1-4664-b3dc-233e35b2658a` v2, score 90.0, dist 0.0 m, area 206.0 m².

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s)/tower/roof form per evidence (u at -21°).
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/spire detail as documented; lettering not modelled.

Heights eave 5.5 m / total 9.0 m from story count and photo proportion.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 11000191 Pelham Library and Memorial Building
Judge agent: 99c0f58b-31e5-4407-a48d-296bf80c8941
Final scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: Remove or evidence the fourth (rear) dormer and add brick quoins; nomination gives centre-front plus one dormer each side.
footprintProblem: none
Confident footprint 18x11.8m versus documented 53x35ft; 1.5-storey brick block with steep slate hipped roof is correct massing.
Three-by-two bay rhythm, recessed arched centre entry, side door with bracketed hood and steps are modelled.
Pedimented dormers, dentil/cornice band, rusticated granite foundation band and chimney at west dormer are present.
Brick, slate and white trim palette matches; quoins and leaded sidelights/fanlight detail are missing but minor.
Window regularity clean; no silhouette regressions beyond extra dormer.
