---
nrhp_ref: '05001627'
name: Anderson--Clark Farmstead
state: utah
county: tooele
city: Grantsville
address: 378 W. Clark St.
gers_id: 5b4919ef-1d45-47e6-bb3d-dd03d5b323a3
overture_version: 5
status: held
lon: -112.47771085
lat: 40.60263796666667
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001627.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001627.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001627
anchor:
  lon: -112.47771085
  lat: 40.60263796666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b69d5b8d911e5cc03ac54f88254d44403da6a43d941e5cc0cf842689254d44407346393d941e5cc0efc3e688214d444044b1cba6921e5cc08483bd89214d4440795160a6921e5cc030f5f3a6224d444080fdc68d911e5cc030f5f3a6224d4440b69d5b8d911e5cc03ac54f88254d4440
  bbox:
  - -112.4777979
  - 40.6025859
  - -112.4776338
  - 40.602708
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 05001627 — Anderson--Clark Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1941 red brick Minimal Traditional/Colonial Revival Clark house ~2,700 sq ft main floor full basement, symmetrical south facade simple gable cornice returns, paneled door Federal pediment surround, flanking tripartite picture windows brick hoods, 1/1 side windows, basement glass-block wells. Farmstead outbuildings (barns/shelters/granary) NOT modelled. NPS Text Sec.7 + Photos viewed.

## Match decision

Score 38.9 margin, 1.1m, 165.6m2; strong match for main house.
Anchor = footprint ring vertex-mean (-112.47771085, 40.60263796666667), never the NRHP point [-112.47771516799997, 40.60271777000003].
Footprint 165.6 m2, dist 1.1 m, score 38.9, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 4.2 m, total 6.8 m. Eave 4.2m, ridge 6.8 from photos; Overture ML 5.1 approx.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Chimney seated, simple front gable + cornice returns emphasized, enlarged tripartite picture windows with brick hoods, Federal door pediment/surround, red-brick tone, basement glass-block windows densified.

## Judge reviews

# Independent judge — 05001627 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/3/3/2/4 = 3.00
Verdict: HELD
Largest discrepancy: Roof reads hipped rather than front-gabled, Federal door pediment/tripartite picture windows are small, red brick reads beige and chimney floats in opposite render.
footprintProblem: none

Fix instructions: Seat chimney, restore simple front gable with cornice returns, enlarge tripartite windows/brick hoods and door surround, red-brick tone, basement glass-block wells.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Roof still reads hipped vs front-gabled photo; tripartite windows/door pediment small bowties
footprintProblem: none
Regression check / justification: Regression: chimney seated, windows regular placement/bowtie, no float. Massing roof form below bar.
