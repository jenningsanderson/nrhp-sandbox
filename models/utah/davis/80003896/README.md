---
nrhp_ref: 80003896
name: Randall, Melvin Harley, House
state: utah
county: davis
city: Centerville
address: 390 E. Porter Lane
gers_id: a3251257-2bd4-4b28-acec-3a55ebd74499
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.87275856666668
lat: 40.91277813333333
eave_height_m: 6.0
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003896.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003896.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003896
anchor:
  lon: -111.87275856666668
  lat: 40.91277813333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002f41576cddf75bc0f1d93a38d87444401e047866ddf75bc02efe5b6ed574444001c68e21dbf75bc0bcb84379d574444078279f1edbf75bc070f32103d474444026d35746d9f75bc0d52e5c0cd4744440c0ae264fd9f75bc0e5cf5c4cd87444402f41576cddf75bc0f1d93a38d8744440
  bbox:
  - -111.8728896
  - 40.9127201
  - -111.8726364
  - 40.9128509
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
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003896 — Randall, Melvin Harley, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1875 2-story stone hall-and-parlor, 2 rooms wide, symmetrical door-window-door facade 1st floor, matching 6/6 windows no center opening 2nd floor, 1-story frame rear addition forming H plan, undecorated cornice/lintels, plain pilaster door surround, wall under cross gable set back creating narrow porch, later utility/bath addition west, aluminum siding on frame section. Photos p.1 viewed (from NE). Facade north.

## Match decision

Point-in-footprint score 90, 0.0 m, 246 m2; accepted. Chosen GERS a3251257-2bd4-4b28-acec-3a55ebd74499, score 90.0, dist 0.0 m,
area 245.5 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87275856666668, 40.91277813333333), never the NRHP
point [-111.87282578099996, 40.912822463000055]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 6.0 m, total 8.5 m. Eave 6.0/ridge 8.4 m, 2-story photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003896.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003896.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003896


- Overture 2026-12-16.0 footprint a3251257-2bd4-4b28-acec-3a55ebd74499 (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

sharpened north door-window-door facade with pilaster door surrounds and taller center window, narrow cross-gable porch cover, rear H addition given pitched gable roof and aluminum-siding courses.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 80003896 Randall, Melvin Harley, House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: North door-window-door facade rhythm and narrow cross-gable porch are weak; rear H addition has flat-ish roof and stone is flat taupe.
footprintProblem: none
Fix instructions: Sharpen symmetrical facade, pilaster door surrounds and set-back porch; pitch rear addition roof, differentiate aluminum siding frame section.
Regression check: Windows regular; no floating features; porch small/open; silhouette long stone block; addition overlaps.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: north door-window-door rhythm and narrow cross-gable porch remain weak; stone is flat taupe.
footprintProblem: none
Regression check: rear H addition now pitched with siding courses, pilaster surrounds present, windows mostly regular.
Justification: Improvements are incremental; facade identity still does not read clearly enough to pass.
