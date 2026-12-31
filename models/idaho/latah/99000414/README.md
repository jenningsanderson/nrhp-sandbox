---
nrhp_ref: '99000414'
name: Kirby, Thomas, House
state: idaho
county: latah
city: Kendrick
address: 102 N. 9th St.
gers_id: d63eedb0-fa32-46a0-b8d4-f194d3a7c4f5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.645566075
lat: 46.6141839625
eave_height_m: 6.4
total_height_m: 12.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000414.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000414.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000414
sculpt: sculpt.py
anchor:
  lon: -116.645566075
  lat: 46.6141839625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000296101a752295dc0442d72f49d4e474088693a9652295dc028deb7109a4e47400ddefc2b50295dc01cd4d9249a4e4740ef963f3a50295dc0b5e8537d9d4e4740ba1050864f295dc0c72533839d4e47409cc992944f295dc0ae0507c5a04e474047382d7851295dc0378dedb5a04e474024be6e6c51295dc03e2883fe9d4e4740296101a752295dc0442d72f49d4e4740
  bbox:
  - -116.6456697
  - 46.6140767
  - -116.6454788
  - 46.6142813
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000414 — Kirby, Thomas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Tall two-story Queen Anne wood house, T-shaped cross-gable original plan amplified 1900/1910 additions to eleven rooms, square bay on south-facing gable end, upper-story square tower steep flared pyramidal roof with two-tier corner porches in southwest/southeast angles, elongated gabled ell north of west-facing gable, shed lean-to in angle, four major clipped gables west/south/east, three brick chimneys, novelty drop siding, decorative shingles between upper windows/clipped gables and story band, wall dormers flanking south gable and on eastern ell, secondary pavilion under wrap porch southeast, shed porch northeast, Queen Anne sash/doors, stick balustrades. Photos NW, NE, west.

## Match decision

Point-in-footprint score 90, irregular 14.6x22.6m outline; outline simplifies bays/porches/tower so wrong-shape in detail, massing follows footprint extents. Chosen d63eedb0-fa32-46a0-b8d4-f194d3a7c4f5 v4 score 90.0, dist 0.0 m,
area 234.8 m2. Anchor = footprint ring vertex-mean (-116.645566075, 46.6141839625),
never the NRHP point (-116.64564051299999, 46.61412937600005).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 6.4 m / total 12.05 m from nomination form, documented dimensions
and photo proportion. Wall [0.9, 0.87, 0.8, 1], roof [0.36, 0.33, 0.3, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

Square tower taller with steep flared pyramidal roof and finial, two-tier corner porches with stick rails, square bays windowed on three faces, shingle gable ends/story band, wall dormers, white Queen Anne siding. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.96, 0.94, 0.89, 1], roof [0.38, 0.35, 0.32, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard; eave 6.4 m / total 12.05 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — stage-3 — 99000414 Kirby, Thomas, House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3
- openings/bays: 2.5
- features: 2
- materials/color: 2.5
- footprint fit: 2.5
- mean: 2.50

## Verdict
HELD

## Largest discrepancy
Square tower with steep flared pyramidal roof, two-tier corner porches, square bays and clipped gables barely read; grey-brown walls vs white Queen Anne siding/shingle detail.

## footprintProblem
wrong-shape

Cross-gabled T-plan massing, chimneys and wrap-porch slab present.

## Independent re-judge (stage-5 candidate)

Taller square tower with flared pyramidal roof, two-tier corner porches, windowed square bays and white siding now read; clipped-gable/shingle detail remains weak and wrong-shape cap stands.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Irregular outline simplifies bays/porches/tower and the rear ell is a blank white slab under an oversized dark roof
footprintProblem: wrong-shape
