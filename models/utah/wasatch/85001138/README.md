---
nrhp_ref: 85001138
name: Stewart, Samuel W., Ranch House
state: utah
county: wasatch
city: Woodland
address: Off UT 35
gers_id: 9fb93e69-912b-4046-8a6e-c0b5db960b63
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.13558920000001
lat: 40.55730306666667
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001138
anchor:
  lon: -111.13558920000001
  lat: 40.55730306666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000036be405aadc85bc08718af7955474440555051f5abc85bc0e696b1fc54474440d27135b2abc85bc039bde6b0564744401e8d43fdaec85bc08626e4de574744409a94826eafc85bc0815b77f35447444030e76388adc85bc0fff224445447444036be405aadc85bc08718af7955474440
  bbox:
  - -111.1357075
  - 40.5572591
  - -111.1354795
  - 40.5573691
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001138 — Stewart, Samuel W., Ranch House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

c.1913 Samuel W. Stewart Ranch House: one-story log hall-and-parlor house, rectangular, broad side to street, central door flanked by window each side, 2/2 double-hung windows, lean-to addition on south rear replacing open porch, small gable roof over porch, smaller east gable window, exterior horizontal aluminum siding over sawed logs. Photos p.1 viewed (northeast corner). Section 7 read.

## Match decision

Top candidate score 33.8 (<34), margin 33.8, 146 m2, 6.2 m; <=25 m rule size convergence. Identity held (score just below bar).
Anchor = footprint ring vertex-mean (-111.13558920000001, 40.55730306666667),
never the NRHP point [-111.13549521399995, 40.55722481000004]. Footprint 145.6 m2,
dist 6.2 m, score 33.8, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.4 m, total 6.2 m. Eave 3.4/ridge 6.2 m one-story gable; Overture height 4.30 m roof mean.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Lowered main roof pitch, horizontal aluminium siding bands over log walls, smaller east gable window, porch posts/rail regularised. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 85001138 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Hall-and-parlor front, lean-to and small porch gable read, but roof is over-steep/deep and aluminium-over-log wall and east gable window are generic.
footprintProblem: unsure-match

Fix instructions: Lower roof pitch, horizontal aluminium siding, smaller east gable window, confirm just-below-bar trace.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Hall-and-parlor front and lean-to read, but roof remains over-steep/deep and aluminium-over-log walls generic vs photo.
footprintProblem: unsure-match
Regression check: Windows regular; lean-to roof overlaps; no floating features; silhouette steep.
Justification: Pale siding palette plausible; score just below bar, identity unproven in cache, HELD.
