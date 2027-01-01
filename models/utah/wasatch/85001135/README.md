---
nrhp_ref: 85001135
name: Stewart Ranch Foreman's House
state: utah
county: wasatch
city: Woodland
address: Off UT 35
gers_id: 5c06ce1f-01cc-46ae-a4b9-b4bd7dd1d9ee
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.13584056666667
lat: 40.557881216666665
eave_height_m: 4.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001135.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001135.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001135
anchor:
  lon: -111.13584056666667
  lat: 40.557881216666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c3f352b1b1c85bc0ee2994e068474440285a03a5b2c85bc02fa3586e694744400ffe8f5db3c85bc0310bed9c66474440cf5cf11eb1c85bc067f6d44565474440708802c7afc85bc03b1dc87a6a4744404cc3f011b1c85bc088fc8e3c6b474440c3f352b1b1c85bc0ee2994e068474440
  bbox:
  - -111.1359476
  - 40.5577781
  - -111.1357286
  - 40.5579601
publishable: false
footprint_problem: none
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
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001135 — Stewart Ranch Foreman's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1919 Stewart Ranch Foreman's House: log house with rear crosswing, dormer with aluminum siding on sides, asphalt shingle roof, aluminum siding in gable ends of house/porch, shed-roof porch canopy over east doorway, exterior stairway on west to gable-end doorway, south facade with central gable/dormer and porch. Photos p.1 viewed (south facade). Section 7 read (description page rotated in scan; continuation + photo used).

## Match decision

Top candidate score 37.3, margin 23.5, 189 m2, 2.7 m. Confident.
Anchor = footprint ring vertex-mean (-111.13584056666667, 40.557881216666665),
never the NRHP point [-111.13585068199995, 40.557764951000024]. Footprint 189.3 m2,
dist 2.7 m, score 37.3, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.2 m. Eave 4.6/ridge 7.2 m 1.5-story log house; Overture height 3.25 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Emphasised south central cross gable with bargeboard/finial and open south porch, aluminium horizontal siding bands in gable ends, bracketed shed canopy over east door, log banding with plain texture. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 85001135 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Rear crosswing, dormer and exterior stair present, but south central gable/dormer and porch and aluminium gable siding do not read.
footprintProblem: none

Fix instructions: Emphasise south gable/dormer/porch, aluminium siding in gable ends, shed canopy over east door, log texture.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Log banding and crosswing read, but south central gable/porch and aluminium gable siding are at edge/weak vs south-facade photo.
footprintProblem: none
Regression check: Windows regular; canopy overlaps wall; no floating features; silhouette acceptable.
Justification: Log palette plausible, footprint confident; mean below bar.
