---
nrhp_ref: '12001101'
name: Anderson, Arthur Olaf and Helen S., House
state: arizona
county: pima
city: Tucson
address: 5505 N. Camino Escuela
gers_id: 5e4bf671-a9d2-4765-9b99-0df18041343b
overture_version: 2
status: finished
held_reason: null
lon: -110.93144055
lat: 32.306422
eave_height_m: 3.7
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001101.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001101.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12001101
sculpt: sculpt.py
anchor:
  lon: -110.93144055
  lat: 32.306422
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000382630429dbb5bc06450b7fd3c2740402cff10d19ebb5bc00b2593533b2740403fcffaef9cbb5bc09d67ec4b36274040a38e33f29ebb5bc0ce397826342740408578245e9ebb5bc0ce3fb09932274040b1d52f229bbb5bc09706d90d36274040c8e64fc09bbb5bc031f378b537274040990cc7f399bb5bc0e37d0ba1392740404b83ec069bbb5bc0588e90813c274040f767507e9cbb5bc006966df13a274040382630429dbb5bc06450b7fd3c274040
  bbox:
  - -110.9315763
  - 32.3062317
  - -110.9312715
  - 32.3065488
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12001101 — Anderson, Arthur Olaf and Helen S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1937 Joesler Rancho Revival inverted-U, 2336 sq ft, pale-gold stucco burnt-adobe, Mission-tile cross-gables, projecting living-room gable wing, covered entry porch, trapezoidal bay, textured brick chimney, shutters. Section 7 read.

## Match decision

Chosen GERS `5e4bf671-a9d2-4765-9b99-0df18041343b` v2, score 39.6, dist 0.4 m,
area 461.7 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 0.4m'].
score39.6 dist0.4m area462m2; inverted-U footprint extent fits.
Anchor = footprint ring vertex-mean (-110.93144055, 32.30642200), never the NRHP point
(-110.93148692999995, 32.30638292800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 28×19 m modelled mass on footprint axes
   (u at 69.4°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 3.7 m / total 6.4 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix round (az7-2)

5. Stage 5 fix: 28x19 extent shrunk to documented 2336sqft inverted-U with real courtyard void and clean separated cross-gables; trapezoidal 3-facet glass bay added, shuttered front windows, courtyard porch, brick-banded chimney. Regression vs stage 3: documented identity features and regular opening rhythm kept, no unevidenced dormers/signage added; complexity only where judge cited missing documented form. Palette wall [0.86, 0.74, 0.52, 1] roof [0.62, 0.32, 0.22, 1] accent(dark glass) [0.14, 0.16, 0.16, 1], texture stucco; flat roofs pale trim where applicable. Awaiting independent re-judge; held caveats above unchanged.

## Judge reviews

# Judge review — 12001101 Anderson, Arthur Olaf and Helen S., House

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: model extent/area far exceeds 2,336 sq ft house and 462 m2 footprint; trapezoidal bay and shutters absent, cross-gables overlap messily
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Inverted-U courtyard suggestion, projecting gable wing, covered porch columns, chimney, pale-gold stucco and red Mission tile are documented elements. Porch/chimney placement and overlapping roof planes muddy silhouette; bay rhythm generic.

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7 / substitute evidence in cache-az7-2 (NPS Photos PDFs placeholder/not-digitized for most refs; labelled honestly), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf (candidate verified identical to rounds/stage-5.gltf). Materials judged from sculpt.py palette/README, not render wash alone. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Identity caps applied honestly.

Final scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: trapezoidal bay and shutters not legible from render viewpoint; bay rhythm partly inferred
footprintProblem: none

### Critique
Inverted-U plan at documented 2,336 sq ft with real courtyard void, clean separated Mission-tile cross-gables, projecting living-room gable wing, covered courtyard entry porch, trapezoidal three-facet glass bay, shuttered front windows and brick-banded chimney per Section 7. Pale-gold stucco [0.86,0.74,0.52] with tile [0.62,0.32,0.22] matches. Footprint 462 m2 (dist 0.4 m) includes courtyard; 18x16 m extent fits, footprint 3.

### Regression / detail check
Vs stage-3: 28x19 m overfill shrunk, messy overlapping gables separated, bay/shutters added - improvement, no regression. Openings regular, no irregular overlap. Chimney/porch/bay silhouette documented; no unevidenced dormers/signage.
