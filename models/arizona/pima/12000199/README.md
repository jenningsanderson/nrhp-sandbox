---
nrhp_ref: '12000199'
name: Arivaca Schoolhouse
state: arizona
county: pima
city: Arivaca
address: 17180 W. 4th St.
gers_id: 182007fe-d6ef-452d-acf2-f4f672fbb95a
overture_version: 2
status: held
held_reason: identity rests on named footprint, NRHP point bogus
lon: -111.33002046
lat: 31.57622702
eave_height_m: 3.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000199.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000199.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000199
sculpt: sculpt.py
anchor:
  lon: -111.33002046
  lat: 31.57622702
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000df9277691ed55bc0792e426788933f40bae46ec61fd55bc04906cab788933f405505590520d55bc014a80f6e7c933f40af53f6a71ed55bc043d0871d7c933f40df9277691ed55bc0792e426788933f40
  bbox:
  - -111.3300794
  - 31.5761126
  - -111.3299812
  - 31.5763049
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: identity rests on named footprint, NRHP point bogus
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000199 — Arivaca Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1879/1920s adobe schoolhouse 22x68 ft, smooth plaster, wood-frame gable-end roof corrugated steel, two main rooms. Section 7 read.

## Match decision

Chosen GERS `182007fe-d6ef-452d-acf2-f4f672fbb95a` v2, score 25.0, dist 266.2 m,
area 164.4 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ["name-sim 1.00 'Arivaca Schoolhouse'"].
identity_held: named candidate 'Arivaca Schoolhouse' 266m from NRHP point, 164m2 20.7m long matches 22x68ft; rejected 47m2 polygon-overlap sheds at point (wrong size).
Anchor = footprint ring vertex-mean (-111.33002046, 31.57622702), never the NRHP point
(-111.33044974599996, 31.578690114666717).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.7×6.7 m modelled mass on footprint axes
   (u at 90°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 3.4 m / total 5.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix round (az7-2)

5. Stage 5 fix: exact mass kept; generic 4-window rhythm replaced by two-room grouping (3 tall sash/room/side, centre seam gap), corrugated roof panelized, foundation/corner boards/gable vent added. Regression vs stage 3: documented identity features and regular opening rhythm kept, no unevidenced dormers/signage added; complexity only where judge cited missing documented form. Palette wall [0.9, 0.83, 0.71, 1] roof [0.6, 0.62, 0.64, 1] accent(dark glass) [0.12, 0.15, 0.18, 1], texture stucco; flat roofs pale trim where applicable. Awaiting independent re-judge; held caveats above unchanged.

## Judge reviews

# Judge review — 12000199 Arivaca Schoolhouse

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: opening rhythm generic/inferred; identity rests on named footprint 266 m from bogus NRHP point, though name and 22x68 ft size converge
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Exact 20.7x6.7 m one-story mass, gable-end corrugated-steel roof, smooth plaster palette and center seam between original/addition rooms are faithful. Four regular windows per side and end door plausible but not photo-verified in cache (text-led); auxiliary rooms/porch detail absent. Named-footprint identity is stronger than assumptive cases, footprint 3, but mean below pass bar.

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7 / substitute evidence in cache-az7-2 (NPS Photos PDFs placeholder/not-digitized for most refs; labelled honestly), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf (candidate verified identical to rounds/stage-5.gltf). Materials judged from sculpt.py palette/README, not render wash alone. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Identity caps applied honestly.

Final scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: identity rests on named footprint 266 m from bogus NRHP point (name and 22x68 ft size converge); auxiliary rooms not differentiated
footprintProblem: none

### Critique
Exact documented 22x68 ft (20.7x6.7 m) adobe schoolhouse, smooth plaster palette [0.9,0.83,0.71], wood-frame gable-end corrugated steel roof now panelized, two-room opening grouping (three tall sash per room per side, centre seam gap), foundation, corner boards and gable vent per Section 7. Named 'Arivaca Schoolhouse' footprint 164 m2 matches size; rejected sheds at NRHP point were wrong size, so footprint 3 despite point offset.

### Regression / detail check
Vs stage-3: generic rhythm replaced by documented two-room grouping and corrugation panelized - improvement, openings regular with seam gap, no overlap regression. No unevidenced dormers/signage/chimney; gable vent present.
