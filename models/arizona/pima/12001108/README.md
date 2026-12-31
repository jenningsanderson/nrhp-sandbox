---
nrhp_ref: '12001108'
name: Woollen, Herbert and Irma, House
state: arizona
county: pima
city: Tucson
address: 4925 N. Camino Antonio
gers_id: 2b5c798b-4d6a-44da-978e-afaccb6bd301
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.92714525
lat: 32.29686968
eave_height_m: 3.8
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12001108
sculpt: sculpt.py
anchor:
  lon: -110.92714525
  lat: 32.29686968
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000f180b22957bb5bc0718797f100264040aa8fd14b56bb5bc03be466b8012640407a4db45057bb5bc02de8bd3104264040af88505b59bb5bc0ff27dab001264040bbacd39258bb5bc0d139e40bff2540405cbba3b558bb5bc0a730009efe2540409aba867453bb5bc0ebd511d1f925404077d0364852bb5bc0f5fb5987fe2540401030044a54bb5bc030849cf7ff254040936a44d554bb5bc0e967452ffe2540405d37a5bc56bb5bc0595f6e4100264040f180b22957bb5bc0718797f100264040
  bbox:
  - -110.9273289
  - 32.2966863
  - -110.9268971
  - 32.297003
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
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

# 12001108 — Woollen, Herbert and Irma, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1950 Joesler Sonoran Revival crescent-plan hilltop house, oversized picture windows both view sides, simple sculptural massing, integral garage NW end. Section 7 read.

## Match decision

Chosen GERS `2b5c798b-4d6a-44da-978e-afaccb6bd301` v2, score 90.0, dist 0.0 m,
area 553.0 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint score90 area553m2 incl garage/passageway; shrunk to crescent house+garage.
Anchor = footprint ring vertex-mean (-110.92714525, 32.29686968), never the NRHP point
(-110.92711499999996, 32.29680100000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 34×15 m modelled mass on footprint axes
   (u at -26.3°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 3.8 m / total 4.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix round (az7-2)

5. Stage 5 fix: 34x15 slabs replaced by 6-segment crescent arc (~290m2) with stepped parapet heights, rounded corners, canales, picture windows both sides, garage-end segment with panelled door, entry surround. Regression vs stage 3: documented identity features and regular opening rhythm kept, no unevidenced dormers/signage added; complexity only where judge cited missing documented form. Palette wall [0.9, 0.85, 0.76, 1] roof [0.8, 0.76, 0.7, 1] accent(dark glass) [0.09, 0.13, 0.18, 1], texture stucco; flat roofs pale trim where applicable. Awaiting independent re-judge; held caveats above unchanged.

## Judge reviews

# Judge review — 12001108 Woollen, Herbert and Irma, House

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 2/4/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: crescent-plan hilltop house flattened to 34x15 m rectangular slabs overfilling 553 m2 footprint; sculptural stepped/angled wall planes absent
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Oversized picture windows on both view sides are the strongest feature and correctly regular; integral garage suggested. Flat parapet roofs plausible for Sonoran Revival, but entry surround, canales, rounded corners and crescent curvature absent; garage/passageway included in footprint.

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7 / substitute evidence in cache-az7-2 (NPS Photos PDFs placeholder/not-digitized for most refs; labelled honestly), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf (candidate verified identical to rounds/stage-5.gltf). Materials judged from sculpt.py palette/README, not render wash alone. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Identity caps applied honestly.

Final scores: 4/4/3/3/3 = 3.4
Verdict: HELD
Largest discrepancy: stepped/angled sculptural wall planes still read as segmented slabs; materials palette generic pale stucco
footprintProblem: none

### Critique
Crescent plan now legible as six arc segments (~290 m2) with stepped parapet heights, rounded corners, canales, oversized picture windows on both view sides, garage-end segment with panelled door and entry surround per Section 7. Point-in footprint score 90, 553 m2 incl. garage/passageway; model extent fits within it, footprint 3 (problem none, not too-big after shrink). Openings strong; features/materials only adequate - Sonoran Revival sculptural planes simplified, palette [0.9,0.85,0.76] generic. Mean 3.4 below pass bar.

### Regression / detail check
Vs stage-3: 34x15 m slabs replaced by documented crescent - improvement, picture windows regular on both sides, no overlap regression. Canales/garage/entry silhouette present; no unevidenced dormers/signage/chimney.
