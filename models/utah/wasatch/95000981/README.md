---
nrhp_ref: 95000981
name: Midway Social Hall
state: utah
county: wasatch
city: Midway
address: 71 E. Main St.
gers_id: 25c84a6b-8263-463c-9820-513725cb5f2c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.471092925
lat: 40.512454
eave_height_m: 5.5
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000981.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000981.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000981
anchor:
  lon: -111.471092925
  lat: 40.512454
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003bc8ebc124de5bc004bae5d99b41444098f2c6ee27de5bc08c6fdeee9b414440ec072b0428de5bc04ffa8c5594414440c37de4d624de5bc0c6449440944144403bc8ebc124de5bc004bae5d99b414440
  bbox:
  - -111.4711924
  - 40.5123368
  - -111.4709935
  - 40.5125712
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

# 95000981 — Midway Social Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1898 Midway Social Hall: one-story pot-rock coursed rubble, Greek Revival suggestions, one-part block, symmetrical principal south facade, tall wood double-hung windows with pedimented lintels, stucco-moulded triple-light entry doors with large transom, west facade four small double-hung windows, east two windows, north loading docks/basement entry, eave height 18 ft, modest wood cornice, hip roof asphalt shingles, connected stepped-gable pot-rock building east separately owned NOT modelled. Photos p.1 viewed (south front). Section 7 read.

## Match decision

Named point-in-footprint top candidate 'Midway Social Hall' score 115.0, 421 m2. Confident.
Anchor = footprint ring vertex-mean (-111.471092925, 40.512454),
never the NRHP point [-111.47099597199997, 40.512568298000076]. Footprint 420.7 m2,
dist 0.0 m, score 115.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Midway Social Hall'. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.5 m, total 8.4 m. Eave 5.5 m (18 ft per Section 7), hip ridge 8.4 m; Overture height 6.09 m corroborates.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Pedimented lintels over front/side windows, triple-light entry (sidelights + large transom), bracketed wood cornice, coursed-rubble horizontal banding; west-four/east-two counts retained and differentiated. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 95000981 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Pot-rock hip-roof hall, tall windows and transomed entry read, but modest wood cornice, pedimented lintels, triple-light doors and west-four/east-two window counts are not clearly differentiated.
footprintProblem: none

Fix instructions: Verify side window counts/orientation, pedimented lintels, triple-light entry with large transom, cornice and coursed-rubble tone.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Pot-rock hip-roof hall and tall front windows read, but cornice, pedimented lintels, triple-light entry and west/east counts are muted vs photo.
footprintProblem: none
Regression check: Windows regular; banding strips on side wall; no floating features; silhouette low/wide.
Justification: Stone palette correct, footprint confident; mean below bar.
