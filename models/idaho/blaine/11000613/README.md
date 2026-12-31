---
nrhp_ref: '11000613'
name: Fox--Worswick House
state: idaho
county: blaine
city: Hailey
address: 119 E. Bullion St.
gers_id: f9543bc8-e871-48af-851a-cb0d768d0848
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.314293525
lat: 43.522827275
eave_height_m: 6.1
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000613.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000613.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000613
sculpt: sculpt.py
anchor:
  lon: -114.314293525
  lat: 43.522827275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000009eee3cf11c945cc0d961a7b3eec245403e6d9e341e945cc04b9352d0edc2454044ff5fd01d945cc093e92ba3ecc2454097fa1e9a1e945cc052706715ecc245404aeaa97a1e945cc0349f73b7ebc24540851964dc1e945cc08841aa72ebc245400e4526851e945cc0b883c76deac24540af9bad171e945cc0a09d1dbaeac2454026cfabf01d945cc0d0978345eac245403882548a1d945cc0cff3a78deac24540a4946b651d945cc0a6eac31feac24540e6e555421c945cc0828472eceac24540922c16751c945cc0bdf84784ebc245403a18fbdc1a945cc093e92ba3ecc24540d4c21b881b945cc0396ae0a2eec2454009d341a81c945cc01b0fb6d8edc245409eee3cf11c945cc0d961a7b3eec24540
  bbox:
  - -114.3143836
  - 43.5227699
  - -114.3141396
  - 43.5229096
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000613 — Fox--Worswick House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story gable-front-and-wing house, modest Queen Anne ornament, built around one-story cottonwood log cabin core, T wing centered on west elevation, one-story shed addition NW, two-story north addition, beveled wood siding, ridged metal roofs, one-story hipped front porch across south elevation with spindlework rail/supports and pediment entry extension, 2/2 sash, paired gable windows. Photos in Text PDF: south front, east/west elevations, porch detail, outbuilding. Photos PDF placeholder.

## Match decision

REJECTED nearest e6415157 (30.4m, SE across Bullion St) - house south elevation faces Bullion so house stands north of street. Chosen f9543bc8 (32.2m, NW of point, complex 17-point outline area 170m2 matching compound plan/porch); assumptive flag, beyond 25m rule, justified by street-side + plan convergence.
Confidence: medium (assumptive, street-side convergence). Candidate score 7.8, dist 32.2m,
area 170.3m2, Overture height 5.539328098297119.
Anchor = footprint ring vertex-mean (-114.314293525, 43.522827275), never the NRHP point
(-114.31422882199996, 43.522482731000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 29°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 6.1 m / total 8.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.82, 0.8, 0.72, 1], roof [0.55, 0.56, 0.58, 1], accent [0.92, 0.9, 0.85, 1], texture clapboard.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Stage-5 fix (2026-12-30)

Hipped front porch rebuilt (hip roof seated on beam/spindle supports, deck, spindlework rail, brackets, pediment entry extension — no flat shed canopy/slab); gable-front-and-wing/T-wing massing clarified, 2/2 sash rhythm densified front/wing/sides with gable sash, shed addition lightened, plain dark sash with wall baseColorFactor; chimney capped at documented total. Openings offset from model/wing centres.
`rounds/stage-5.gltf` = `candidate.gltf` (sculpt.py no-args). Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Judge reviews

# Independent judge — stage-3 — 11000613 Fox--Worswick House

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3
- openings/bays: 2.5
- features: 3
- materials/color: 3.5
- footprint fit: 2.5
- mean: 2.9

## Verdict
FAIL

## Largest discrepancy
Hipped front porch with spindlework/pediment becomes a flat shed canopy; gable-front-and-wing/T-wing massing and 2/2 sash rhythm are sparse/confused in rotation.

## footprintProblem
true — REASSIGNMENT plausible (nearest across Bullion correctly rejected; house faces south to street) but assumptive at 32.2 m beyond 25 m rule; footprint capped below 3.

## Final — independent re-judge stage-5 (2026-12-30)

Method: independent re-judge (not sculptor); rendered rounds/stage-5.gltf in 4 rotations (azimuth 0/90/180/270), regression-checked against stage-3 renders, compared with cache-tranche2-2 nomination text/photos. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped, Miller/Rialto identity caps applied.

## Final scores
- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.5
- materials/color: 3.5
- footprint fit: 2.5
- mean: 3.3

## Verdict
FAIL

## Largest discrepancy
Hipped spindlework porch and denser 2/2 sash improve on stage-3 with no regression, but gable-front-and-wing/T-wing roof massing remains confused and rear elevations near-blank.

## footprintProblem
true — REASSIGNMENT plausible but assumptive at 32.2 m beyond 25 m rule; footprint capped below 3.
