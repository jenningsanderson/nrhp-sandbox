---
nrhp_ref: '83000281'
name: Watt, W. H., Building
state: idaho
county: blaine
city: Hailey
address: 120 N. Main St.
gers_id: 452e0c7d-6146-4055-b9c2-69176414402f
overture_version: 1
status: finished
held_reason: null
lon: -114.315734275
lat: 43.520568125
eave_height_m: 7.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000281
sculpt: sculpt.py
anchor:
  lon: -114.315734275
  lat: 43.520568125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c291f6f532945cc082604491a4c245405b44149337945cc090be49d3a0c2454019cb4f0537945cc0553607639fc24540b7b8c66732945cc0b2182b20a3c24540c291f6f532945cc082604491a4c24540
  bbox:
  - -114.315892
  - 43.5204891
  - -114.3155765
  - 43.5206472
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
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

# 83000281 — Watt, W. H., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick commercial building, vertical massing, steeply pitched street-facing gable with patterned metal siding in gable, one-story gabled rear section, three-bay front, central entrance flanked by large sash with Queen Anne upper lights and segmental arches, c.1968 two-story porch with turned posts and balcony, Carbonate St side windows/doors, chimney at junction. Photo: view from west.

## Match decision

REJECTED top candidate ce57677f merged Main St block (2299m2, Rialto grouping) and 8fd1cbfb annex block; chosen 452e0c7d (7.5m, 26.0x5.6m narrow lot-filling plan matching documented lot + 2-story front/1-story rear) by plan convergence; assumptive flag.
Confidence: medium-high (assumptive, plan convergence). Candidate score 32.5, dist 7.5m,
area 144.9m2, Overture height 4.855707168579102.
Anchor = footprint ring vertex-mean (-114.315734275, 43.520568125), never the NRHP point
(-114.31548688499998, 43.52062147600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 119°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 7.8 m / total 11.2 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.28, 0.2, 1], roof [0.35, 0.32, 0.3, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Stage-5 fix (2026-12-30)

Three-bay front made legible with piers, enlarged segmental-arch sash with Queen Anne upper-light bars both floors and gable light; balcony rebuilt as two-story porch (seated deck/turned posts, balcony rail, upper posts to shed roof); rear-section windows seated on rear walls and upper side sash confined to two-story front section (no detached/floating windows over rear roof); plain dark glass, wall baseColorFactor. Openings offset from front/rear section centres.
`rounds/stage-5.gltf` = `candidate.gltf` (sculpt.py no-args). Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Judge reviews

# Independent judge — stage-3 — 83000281 Watt, W. H., Building

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3.5
- openings/bays: 3
- features: 3.5
- materials/color: 4
- footprint fit: 3
- mean: 3.4

## Verdict
FAIL

## Largest discrepancy
Three-bay front/Queen Anne upper lights/segmental arches reduce in rotation, balcony porch is schematic, rear-section windows appear detached/floating.

## footprintProblem
true — REASSIGNMENT plausible: merged Rialto block and annex correctly rejected for narrow 26.0x5.6 m lot-filling plan matching 2-story front/1-story rear; still assumptive (7.5 m), footprint capped at 3.

## Final — independent re-judge stage-5 (2026-12-30)

Method: independent re-judge (not sculptor); rendered rounds/stage-5.gltf in 4 rotations (azimuth 0/90/180/270), regression-checked against stage-3 renders, compared with cache-tranche2-2 nomination text/photos. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped, Miller/Rialto identity caps applied.

## Final scores
- massing/roof: 3.5
- openings/bays: 3.5
- features: 4
- materials/color: 4
- footprint fit: 3
- mean: 3.6

## Verdict
PASS

## Largest discrepancy
Three-bay segmental-arch front, Queen Anne upper lights, gable light and two-story balcony porch now read, rear windows seated with no floating regression vs stage-3; side/rear sash remain sparse.

## footprintProblem
true — REASSIGNMENT plausible: narrow lot-filling plan matching 2-story front/1-story rear; still assumptive (7.5 m), footprint capped at 3.
