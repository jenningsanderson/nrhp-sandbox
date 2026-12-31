---
nrhp_ref: 79000206
name: Locke, Elijah, House
state: new-hampshire
county: rockingham
city: Rye
address: 5 Grove Rd.
gers_id: c0f23819-53a6-47ba-9cdf-2101134f3278
overture_version: 4
status: finished
held_reason: null
lon: -70.7716367
lat: 42.9923547
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000206.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000206.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000206
sculpt: sculpt.py
anchor:
  lon: -70.7716367
  lat: 42.9923547
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000da61026d61b151c0ccb96f10087f4540802d0a1662b151c0d19e81470a7f4540de5a817c64b151c04f22c2bf087f454092da7a3c63b151c0b6f9da8e047f45409d407d7063b151c00aca236e047f45405061b6ae62b151c076ce05e4017f454021c9acde61b151c0520c9068027f4540fdaa121b62b151c0dba7e331037f45409f77634161b151c05de223bd037f454080892e5e62b151c067c6ec76077f4540da61026d61b151c0ccb96f10087f4540
  bbox:
  - -70.7717582
  - 42.9922452
  - -70.771561
  - 42.9925012
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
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

# 79000206 — Locke, Elijah, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Mid-18th-c. clapboard center-chimney house: two-story main block, one-story rear addition, stone foundation, panelled door in projecting gabled vestibule with sidelights/pilasters, 6/6 sash with molded casings, gable roof cropped eaves, center chimney on ridge, attached carriage barn east of rear addition. Exterior photo: dark weathered clapboard, five-bay front (south) and east side.

## Match decision

Chosen c0f23819 score35.1 dist4.9m area231.6m2 with clear margin over 12fbc4ad (15.7, 24.3m north neighbour). Footprint subdivides into main block / rear addition / carriage barn as described.
Anchor = footprint ring vertex-mean (-70.7716367, 42.9923547), never the NRHP point
(-70.77154179099995, 42.99249494600008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower on footprint axes (u at 23°).
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Refinement: bands/cornices, chimneys, porches/columns, steps as documented;
   lettering not modelled.
5. Fix round: five-bay front, projecting gabled vestibule, sidelights, pilasters and steps moved from the v=6.0 rear-junction wall to the outer v=14.1 facade; carriage barn fenestrated (loft/side windows, trim band) instead of a blank block. Awaiting re-judge; held.

Heights eave 5.6 m / total 8.8 m from nomination form, documented
dimensions and photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 79000206 Locke, Elijah, House
Judge agent: 891d1276-8edf-4126-ae13-c0c7e7f6ea33 (separate judge)
Final scores: 3/2/3/4/4 = 3.2
Verdict: HELD
Largest discrepancy: Five-bay front windows and projecting vestibule are placed on the v=6.0 rear-junction wall (inside/against the rear addition) instead of the outer v=14.1 facade; move facade, vestibule and steps to v=14.1
footprintProblem: none
Section 7/photos: two-story clapboard center-chimney main block, one-story rear addition, projecting gabled vestibule with sidelights/pilasters, 6/6 sash, cropped-eave gable roof, attached carriage barn east of rear addition.
Massing subdivision and center ridge chimney are recognisable and dark weathered clapboard value is apt, but the carriage barn is a large blank block dominating the render.
The decisive defect is orientation: front openings/vestibule sit on the wall abutting the rear addition, so the documented five-bay front does not read on the exterior front elevation; sidelights are also missing.
Match itself is confident (score 35.1, 4.9m, clear margin) and footprint subdivision fits, hence footprint fit scores higher than openings.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Carriage barn remains a large, simply-roofed block relative to the main house
footprintProblem: none
Decisive fix verified in code/render: five-bay front, projecting gabled vestibule, sidelights, pilasters and steps moved from the v=6.0 rear-junction wall to the outer v=14.1 facade; barn fenestrated with loft/side windows and trim band.
No regression vs stage 3 — front regularity and silhouette detail both improve; 3.20→3.80.
Confident match and footprint subdivision unchanged (footprint fit 4).
