---
nrhp_ref: '78000568'
name: Pinal County Courthouse
state: arizona
county: pinal
city: Florence
address: Pinal and 12th Sts.
gers_id: 4e561dfd-f02a-4630-9cbc-464d5f747970
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.38556445
lat: 33.03240563
eave_height_m: 8.2
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000568.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000568.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000568
sculpt: sculpt.py
anchor:
  lon: -111.38556445
  lat: 33.03240563
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bd7ed29ab0d85bc02b5899df1f844040d3bf2495a9d85bc0439a67db1f8440404a213592a9d85bc0e4dc26dc2b84404035e0e297b0d85bc0615a2fe12b844040bd7ed29ab0d85bc02b5899df1f844040
  bbox:
  - -111.3857791
  - 33.0322222
  - -111.3853498
  - 33.0325891
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000568 — Pinal County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

1890-91 two-storey red brick Victorian courthouse, cross/T plan later filled to rectangle, distinctive cupola, west main entrance decorative wood porch + small second-storey balcony, cast lintels spanning paired double-hung windows, metal mansard roof dormers with circular windows, gable above entrance pair attic windows, recessed brick bays.

## Match decision

Chosen GERS `4e561dfd-f02a-4630-9cbc-464d5f747970` v4, score 90.0, dist 0.0 m,
area 1619.8 m², sources OpenStreetMap, Microsoft ML Buildings. point-in-footprint score 90, 1620m2 square footprint incl. additions; modelled mass fills footprint.
Anchor = footprint ring vertex-mean (-111.38556445, 33.03240563), never the NRHP point
(-111.38553830199999, 33.03234125800003).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.03, 0.97, 0.03, 0.97) of footprint extents
   (-20.25, 20.25, -20.0, 20.0) m, u at -90.1°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

5. Fix round (stage-5, judge HELD): mansard rebuilt as steep lower slope (8.2->11.0 m) + shallow upper hip + deck instead of pyramid to 13.8 m, cupola enlarged and clear (drum/arch lights/dome/finial to 19.0 m total), dormers enlarged with legible circular windows on all slopes, entrance bay projection + pilasters + cast lintels, porch grounded on deck/steps, brick deepened and window accent darkened (was cream).

Palette WALL [0.58, 0.3, 0.24, 1] texture `brick` (documented material), ROOF [0.38, 0.4, 0.42, 1],
ACCENT [0.85, 0.82, 0.75, 1]. Heights eave 8.2 m / total 19.0 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 78000568 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 2.5/3/2.5/2.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: mansard is rendered as a huge pyramid/hip burying the distinctive cupola, on a 1620 m2 additions-inclusive square footprint
footprintProblem: too-big

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Two-storey paired-window bays, entrance gable with attic pair, dormers with disc windows, porch/balcony and bands are attempted, but render walls read tan not red brick, dormers are undersized, porch columns dangle at edge, and cupola is barely visible above roof mass. Cross/T plan and recessed brick bays are lost.

## Regression / detail check
Regression/detail: window pairs regular; cupola/dormer silhouette badly under-scaled, circular dormer windows token discs; complexity without legibility.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix); candidate.gltf (=stage-5) render compared with stage-3 render and nomination text/photos in cache-az4-1. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: 1620 m2 additions-inclusive square footprint still swallows cross/T plan and recessed brick bays
footprintProblem: too-big

### Critique
Mansard rebuilt steep lower slope + shallow upper hip + deck instead of pyramid; cupola enlarged/clear with drum, arch lights, dome/finial to 19 m; dormers enlarged with legible circular windows, entrance projection/pilasters/cast lintels, porch grounded, brick deepened from tan.

### Regression / detail check
vs stage-3: cupola/dormer silhouette greatly improved, paired windows regular, porch columns no longer dangle; complexity now legible.

## Re-judge after stage-5 fix (separate critical judge, not sculptor)

Candidate render (= rounds/stage-5.gltf, byte-identical) compared with nomination Section 7/photos in cache-az4-1 and with stage-3 render for regression. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: 1620 m2 additions-inclusive square footprint; cross/T plan still lost in a square block
footprintProblem: too-big

Mansard rebuilt as steep lower slope plus shallow upper hip/deck instead of a pyramid, cupola enlarged and clear with drum/arch lights/dome/finial to 19.0 m, dormers enlarged with circular windows on all slopes, entrance projection/pilasters/lintels and grounded porch/balcony added, matching Section 7. Walls still render tan rather than the documented red brick, so materials stay below bar.

Regression/detail: cupola/dormer silhouette now legible and evidenced, window pairs regular, no invented chimney; dormer count/complexity is documented. Main remaining defects are footprint/additions and brick colour.
