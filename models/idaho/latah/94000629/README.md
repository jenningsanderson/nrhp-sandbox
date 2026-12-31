---
nrhp_ref: '94000629'
name: Hotel Bovill
state: idaho
county: latah
city: Bovill
address: 602 Park St. (ID 3)
gers_id: 319ab1c8-b511-40d8-8a8e-4e0c85d37ac4
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.396436075
lat: 46.860930725
eave_height_m: 5.8
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000629.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000629.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000629
sculpt: sculpt.py
anchor:
  lon: -116.396436075
  lat: 46.860930725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000060f93dfb5b195dc081fe8c1c336e474094313ecc5e195dc012d49574396e47408df5680561195dc0c07f4e9c376e474058e8de1e5f195dc0e062ea53336e474098ce989361195dc040e7244a316e4740709a3e3b60195dc00c6a09432e6e4740dc5669415e195dc0be9877e62f6e474005604daf5e195dc0405deedd306e474060f93dfb5b195dc081fe8c1c336e4740
  bbox:
  - -116.3965806
  - 46.8607868
  - -116.3962391
  - 46.8611284
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000629 — Hotel Bovill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-and-one-half-story gabled wood-frame hotel, cross-gabled store section projecting from right/south end of front elevation; long hotel section 78x36ft, store extension roughly 34x33ft, drop siding east/north, asbestos siding elsewhere; front west elevation shed bay with three grouped two-over-two sash, two entrances and five first-story sash, six original dormers in attic story, full-length porch removed; east rear two first-story sash, four dormers plus two shed dormers, one-story shed addition full length; south store elevation four sash/door and shed dormer, west gabled store front large six-light windows flanking recessed entry, two-over-two sash flanking second-story door, porch/balcony missing; north brick chimney/exterior stair, composition hotel roof, corrugated metal store roof, central brick chimney. Photos camera east and southeast.

## Match decision

Point-in-footprint score 90; rotated L outline matches long hotel plus projecting store ell, simplified in detail so wrong-shape. Chosen 319ab1c8-b511-40d8-8a8e-4e0c85d37ac4 v5 score 90.0, dist 0.0 m,
area 452.1 m2. Anchor = footprint ring vertex-mean (-116.396436075, 46.860930725),
never the NRHP point (-116.39632876999997, 46.860930506000045).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 121 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 4.6 m / total 9.3 m from nomination form, documented dimensions
and photo proportion. Wall [0.76, 0.74, 0.68, 1], roof [0.48, 0.46, 0.44, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

Store ell demoted to documented 34x33 ft and fully windowed (six-light storefront, recessed entry, upper sash/door, porch); hotel first/second-story sash and entrances on all faces, shed bay with grouped sash, six large front dormers plus rear dormers, light siding/roof. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.86, 0.84, 0.78, 1], roof [0.52, 0.5, 0.47, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard; eave 5.8 m / total 9.3 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — stage-3 — 94000629 Hotel Bovill

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3
- openings/bays: 2
- features: 2.5
- materials/color: 2.5
- footprint fit: 2.5
- mean: 2.50

## Verdict
HELD

## Largest discrepancy
Walls mostly blank: documented dormers render as flush roof triangles and first/second-story sash, entrances and storefront glazing are largely missing; store ell oversized and blank.

## footprintProblem
wrong-shape

L-shaped hotel-plus-store massing and dormer count/rhythm present.

## Independent re-judge (stage-5 candidate)

Store ell is demoted/windowed and hotel sash, entrances, shed bay and six front dormers now read, fixing blank walls; materials tint and wrong-shape cap keep it held.

Final scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Grey global tint merges walls and roofs, and the outline simplifies hotel/store ells so footprint fit is capped
footprintProblem: wrong-shape
