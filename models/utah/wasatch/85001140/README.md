---
nrhp_ref: 85001140
name: White, Ethelbert and Stewart, William M., Ranch House
state: utah
county: wasatch
city: Woodland
address: Off UT 35
gers_id: 4f286b9a-ccbc-4eda-99d5-18553fbf9d42
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.13549975000001
lat: 40.55809855
eave_height_m: 3.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001140.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001140.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001140
anchor:
  lon: -111.13549975000001
  lat: 40.55809855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e46c95bbaac85bc07892191472474440aec6c848acc85bc0e3b89dc772474440fb01b452adc85bc0759fd2776d47444031a880c5abc85bc00a794ec46c474440e46c95bbaac85bc07892191472474440
  bbox:
  - -111.1355788
  - 40.5580068
  - -111.1354207
  - 40.5581903
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001140 — White, Ethelbert and Stewart, William M., Ranch House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

Ethelbert White / William M. Stewart Ranch House: log ranch house, west facade in photo with steep gable roof, dark log walls, small windows, moved to present site during ranch operation period. Photos p.1 viewed (west facade). Section 7 read (description page rotated in scan; continuation + photo used, gaps labelled).

## Match decision

Top candidate score 26.5 (<34), margin 25.2, 156 m2, 13.5 m; <=25 m rule size convergence. Identity held (score below bar, description scan rotated).
Anchor = footprint ring vertex-mean (-111.13549975000001, 40.55809855),
never the NRHP point [-111.13537857999995, 40.55794566900005]. Footprint 156.2 m2,
dist 13.5 m, score 26.5, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 6.6 m. Eave 3.6/ridge 6.6 m log house photo proportion; Overture height 3.70 m corroborates eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Removed invented porch (unverified), sized west-facade door/windows to sparse evidence, log banding with plain texture, gable window retained. Trace/porch existence remains unverified in cache. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 85001140 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Steep-gabled dark log mass matches sparse photo evidence, but long rectangle, invented porch and generic small windows are unverified and trace scores below bar.
footprintProblem: unsure-match

Fix instructions: Re-read rotated Section 7/photo, verify trace and porch existence, size windows/door to west facade evidence.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Steep-gabled dark log mass matches sparse west-facade photo, but long rectangle and openings remain unverified; invented porch rightly removed.
footprintProblem: unsure-match
Regression check: Windows regular; no floating features; silhouette plain long gable.
Justification: Log palette but stucco texture; trace below bar and evidence sparse, identity unproven.
