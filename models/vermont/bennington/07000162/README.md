---
nrhp_ref: '07000162'
name: School Street Duplexes
state: vermont
county: Bennington
city: Bennington
address: 343-345 and 347-349 School St.
gers_id: a53cec0f-b591-458f-a9b3-7db4bc08d9bd
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7: pair is now matched, both with full-width porches on posts, central chimneys in each
  house, attic windows and regular rear/side fenestration. Remaining: porch roofs read as flat/shed slabs
  not hipped with five turned posts, wide 1/1 windows with leaded transoms are oversize hourglass shapes,
  side walls stay sparse, and fieldstone foundations are a black band.'
lon: -73.19351400000001
lat: 42.8864925
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000162
  substitute: Photos PDF not digitized; Section 7 text primary; Mapillary 0 panoramas within 300m
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7: pair is now matched, both with full-width porches on posts, central chimneys in each
    house, attic windows and regular rear/side fenestration. Remaining: porch roofs read as flat/shed
    slabs not hipped with five turned posts, wide 1/1 windows with leaded transoms are oversize hourglass
    shapes, side walls stay sparse, and fieldstone foundations are a black band.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.0
footprint_problem: both duplexes merged into one Overture footprint (292m2 vs 2x127m2 + porches); split
  into two masses; NRHP point lies south of footprint
sculpt: sculpt.py
anchor:
  lon: -73.19351400000001
  lat: 42.8864925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000068e89fe0624c52c04b3d0b4279714540d36a48dc634c52c01bb96e4a79714540a3e6abe4634c52c04dd9e90775714540c367ebe0604c52c07d5d86ff747145400a2e56d4604c52c0d3a414747b714540802a6edc624c52c0a320787c7b71454068e89fe0624c52c04b3d0b4279714540
  bbox:
  - -73.193597
  - 42.886383
  - -73.19341
  - 42.886581
publishable: false
---

# 07000162 — School Street Duplexes

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 fbfedf54dff08fb802dacf61a46cbd07), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- Pair of nearly identical c.1916 vernacular Queen Anne duplexes, each 2.5-story, 4 bays wide x 3 deep, 39x35 ft, clapboard, fieldstone foundations (Sec.7).
- Hipped front porches spanning eaves facades with five turned posts, paired central entries, wide 1/1 windows with leaded transoms, polychromatic slate gable roofs, central brick chimneys.

## Match decision

reassigned by corner-lot programme/size at School/County; supplied candidates 269m+ away are other houses, explicitly rejected. Footprint problem: both duplexes merged into one Overture footprint (292m2 vs 2x127m2 + porches); split into two masses; NRHP point lies south of footprint.
Anchor = footprint ring vertex-mean (-73.19351400000001, 42.8864925), never the NRHP point.
Eave 6.8m, total 10.6m; Overture height 11.3.

Materials gap/substitute: Photos PDF not digitized; Section 7 text primary; Mapillary 0 panoramas within 300m

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 3,
openings_bays 2.5, features 2.5, materials_color 3,
footprint_fit 3). Largest discrepancy: Photos not digitized, judged on Sec.7: pair is split correctly but roofs read hip/gable mix, full-width hipped porches with five turned posts/railings are thin slabs (one barely visible), wide 1/1 windows with leaded transoms become oversize irregular black shapes, gable-end 3-bay/attic fenestration and fieldstone foundations are missing/blank.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Both duplexes now match: full-width hipped porch roofs (was one thin slab, second house bare), five turned posts and balustrade rails each, paired central entries; wide 1/1 windows with leaded-transom strips on the front and regular fenestration on rear/side walls of both houses; gable-end attic windows; fieldstone foundation bands; central brick chimneys moved from between the houses to each house centre.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 fbfedf54dff08fb802dacf61a46cbd07). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
