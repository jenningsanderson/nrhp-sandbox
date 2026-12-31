---
nrhp_ref: '82000351'
name: St. Joseph's Catholic Church
state: idaho
county: latah
city: Bovill
address: 1st and Cedar
gers_id: 650d1d2c-aeb5-45b0-b40d-e15f9e561e17
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.39607752500001
lat: 46.858401650000005
eave_height_m: 4.4
total_height_m: 12.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000351.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000351.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000351
sculpt: sculpt.py
anchor:
  lon: -116.39607752500001
  lat: 46.858401650000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bd8a315555195dc005d0decfdf6d47401cd8857a55195dc04bec3598e16d47407d0cb1555d195dc016c50666e06d4740e81ec8305d195dc0d0a8af9dde6d4740bd8a315555195dc005d0decfdf6d4740
  bbox:
  - -116.3963217
  - 46.8583562
  - -116.3958333
  - 46.8584471
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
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

# 82000351 — St. Joseph's Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Frame bungalow-style church, front-facing gable steeper than Parma sibling, outset enclosed entry, steepled cross-gabled belfry with square shingles and small iron cross, narrow clapboards to eaves, molding strip at sill level, elaborate notched bargeboards/brackets, gable apron of vertical strips, exposed rafters, rectangular double-hung nave windows four bays deep, pointed transom over double doors and louvered belfry openings (plain flat modelled), compatible bungaloid rear addition, brick chimney capped at roofline, concrete stoop; moved ca.1935 from Elk River. Photo from southwest.

## Match decision

Point-in-footprint score 90, 37.2x10.0m at First/Cedar; length includes rear addition beyond four-bay nave, so too-big; nave modelled at west/front, rear addition lower east. Chosen 650d1d2c-aeb5-45b0-b40d-e15f9e561e17 v4 score 90.0, dist 0.0 m,
area 222.2 m2. Anchor = footprint ring vertex-mean (-116.39607752500001, 46.858401650000005),
never the NRHP point (-116.39589787399996, 46.858408448000034).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 6 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 4.4 m / total 12.55 m from nomination form, documented dimensions
and photo proportion. Wall [0.92, 0.9, 0.86, 1], roof [0.38, 0.36, 0.34, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

Nave inset at four-bay documented scale in the merged outline with lower/shorter rear addition; cross-gabled steepled belfry with louvered openings and iron cross replacing the squat pyramid; white clapboard, sill molding, rafter brackets, taller nave sash. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.97, 0.96, 0.93, 1], roof [0.4, 0.38, 0.36, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard; eave 4.4 m / total 12.55 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — stage-3 — 82000351 St. Joseph's Catholic Church

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 2.5
- openings/bays: 2.5
- features: 2.5
- materials/color: 2.5
- footprint fit: 2
- mean: 2.40

## Verdict
HELD

## Largest discrepancy
Nave stretched to the 37.2 m merged outline with sparse windows; squat pyramid belfry instead of cross-gabled steepled belfry, grey walls vs white clapboard.

## footprintProblem
too-big

Front gable, outset entry, cross finial and lower rear addition present.

## Independent re-judge (stage-5 candidate)

Cross-gabled steepled belfry with louvered openings/cross, white clapboard and taller nave sash landed; too-big cap stands.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: 37.2m merged outline stretches nave plus rear addition well beyond the four-bay historic church
footprintProblem: too-big
