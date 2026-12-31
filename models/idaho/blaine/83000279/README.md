---
nrhp_ref: '83000279'
name: Fox, J. C., Building
state: idaho
county: blaine
city: Hailey
address: S. Main St.
gers_id: 7562de63-97e3-4651-a48a-134747b7d9ed
overture_version: 1
status: finished
held_reason: null
lon: -114.31510698333334
lat: 43.5187842
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000279
sculpt: sculpt.py
anchor:
  lon: -114.31510698333334
  lat: 43.5187842
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002085460b2b945cc0628acd226fc2454023d74d292f945cc022a7afe76bc245400d45cbcb2b945cc0c1470e2263c245401a3b3cdf2a945cc01b1d46f762c2454098dbbddc27945cc0ea78cc4065c245409e84888a27945cc01ffc1fbb66c245402085460b2b945cc0628acd226fc24540
  bbox:
  - -114.3153785
  - 43.5186452
  - -114.3149134
  - 43.5190166
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 83000279 — Fox, J. C., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story rectangular brick commercial building, flat roof, four symmetrical vertical bays, recessed entries either side of facade, common-bond brick, decorative geometric brick cornice panels, Chicago-style second-story windows with fixed transoms, 1970s shingled awning over remodeled display windows. Photo: view from east, JC FOX lettering (not modelled).

## Match decision

Point-in-footprint score 90 area 857m2 merged block outline; historic store modelled as 16m facade-width scale inset at Main St frontage, depth to rear lot line, neighbouring merged mass not modelled. Merged-footprint flag.
Confidence: medium (merged inset). Candidate score 90.0, dist 0.0m,
area 856.8m2, Overture height None.
Anchor = footprint ring vertex-mean (-114.31510698333334, 43.5187842), never the NRHP point
(-114.31513809799998, 43.51872246600004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -61°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 7.6 m / total 8.3 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.28, 0.2, 1], roof [0.3, 0.26, 0.24, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Stage-5 fix (2026-12-30)

Four symmetrical bays made legible with seated piers, wide Chicago windows plus fixed-transom row, recessed dark entries either side and display windows; awning lowered/seated on posts below upper bays; geometric cornice panels as alternating seated blocks; side/rear sash regularised; plain dark glass, wall baseColorFactor. Openings offset from model centre (merged block inset).
`rounds/stage-5.gltf` = `candidate.gltf` (sculpt.py no-args). Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Judge reviews

# Independent judge — stage-3 — 83000279 Fox, J. C., Building

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3.5
- openings/bays: 2.5
- features: 3
- materials/color: 4
- footprint fit: 3
- mean: 3.2

## Verdict
FAIL

## Largest discrepancy
Four symmetrical bays/Chicago windows reduce to about two readable bays; recessed entries and geometric brick cornice panels weak under awning.

## footprintProblem
true — Merged block outline (857 m2), 16 m facade inset asserted; footprint capped at 3.

## Final — independent re-judge stage-5 (2026-12-30)

Method: independent re-judge (not sculptor); rendered rounds/stage-5.gltf in 4 rotations (azimuth 0/90/180/270), regression-checked against stage-3 renders, compared with cache-tranche2-2 nomination text/photos. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped, Miller/Rialto identity caps applied.

## Final scores
- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.5
- materials/color: 4
- footprint fit: 3
- mean: 3.5

## Verdict
PASS

## Largest discrepancy
Piers, Chicago windows/transoms, recessed entries, seated awning and geometric cornice blocks now read vs stage-3 with no regression; only part of the four-bay symmetry is legible in any single rotation.

## footprintProblem
true — Merged block outline (857 m2), 16 m facade inset asserted; footprint capped at 3.
