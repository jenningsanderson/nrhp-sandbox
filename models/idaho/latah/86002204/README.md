---
nrhp_ref: '86002204'
name: Four-Room House
state: idaho
county: latah
city: Potlatch
address: 1015 Pine St.
gers_id: 9735b9e4-2618-4fe3-86b7-4239781e2550
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.89950089999999
lat: 46.926012225
eave_height_m: 4.0
total_height_m: 6.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002204.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002204.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002204
sculpt: sculpt.py
anchor:
  lon: -116.89950089999999
  lat: 46.926012225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000620f92aa92395dc0134f2ca6887647403e95d39e92395dc0a92ee065867647401b0de02d90395dc0f1225d7d867647403f879e3990395dc0c683d2bc88764740620f92aa92395dc0134f2ca688764740
  bbox:
  - -116.8995768
  - 46.9259765
  - -116.899425
  - 46.9260479
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002204 — Four-Room House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story frame rectangular 20x28ft house, clapboard, hipped overhang roof enclosed rafters/cornice, faces west off-center west door, east door, centered open west portico two posts, recessed east porch enclosed at southeast, two double-hung two-over-two windows each side, stone foundation covered vertical siding, metal roof, concrete-block chimney. Photo from southwest: raised foundation, portico, hip roof.

## Match decision

Top candidate west across Pine with swapped 9.7x12.8m outline rejected; chosen east-of-Pine footprint (house faces west to street) 11.5x7.9m contains documented 8.5x6.1m house with porch/garage merge, too-big; house modelled at documented size, not overscaled. Chosen 9735b9e4-2618-4fe3-86b7-4239781e2550 v4 score 17.8, dist 22.2 m,
area 86.0 m2. Anchor = footprint ring vertex-mean (-116.89950089999999, 46.926012225),
never the NRHP point (-116.89985790999998, 46.926098152000066).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.3 m / total 5.6 m from nomination form, documented dimensions
and photo proportion. Wall [0.92, 0.9, 0.85, 1], roof [0.42, 0.4, 0.38, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

Documented-size house retained inset in merged outline; single documented-size sash two per side (not oversized/paired), panelized hip roof, west portico and enclosed east porch, heights corrected to modelled eave/total. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.95, 0.93, 0.88, 1], roof [0.55, 0.57, 0.55, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard; eave 4.0 m / total 6.55 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — stage-3 — 86002204 Four-Room House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 4
- openings/bays: 3.5
- features: 3.5
- materials/color: 3.5
- footprint fit: 2.5
- mean: 3.40

## Verdict
HELD

## Largest discrepancy
Footprint contains porch/garage merge (11.5x7.9 m vs documented 20x28 ft house) so footprint fit is capped despite house modelled near documented size; windows oversized/paired.

## footprintProblem
too-big

Hipped roof, raised foundation, west portico with steps and clapboard match southwest photo well.

## Independent re-judge (stage-5 candidate)

Documented-size hipped house, west portico, enclosed east porch and single sash per side now read cleanly; too-big cap stands despite good form.

Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Footprint contains porch/garage merge (11.5x7.9m vs documented 20x28ft house), capping footprint fit
footprintProblem: too-big
