---
nrhp_ref: '83003193'
name: Ophir Town Hall
state: utah
county: tooele
city: Ophir
address: 43 S. Main St.
gers_id: cbc57654-13cb-4502-a3e1-8ee815900961
overture_version: 5
status: held
lon: -112.2537542
lat: 40.370293225
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003193.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003193.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003193
anchor:
  lon: -112.2537542
  lat: 40.370293225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e6b56d733e105cc00e27d5e3632f4440acebab063c105cc0c0cb0c1b652f44409a6615913c105cc06c09f9a0672f4440d430d7fd3e105cc01fa0fb72662f4440e6b56d733e105cc00e27d5e3632f4440
  bbox:
  - -112.2538447
  - 40.3702359
  - -112.2536637
  - 40.37035
publishable: false
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: too-big
---

# 83003193 — Ophir Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Ophir Town Hall two-story rectangular 26ft5x24ft6 false-front frame clapboard, belfry on gable ridge near front, concrete basement jail cells windows, wood shingle roof later corrugated steel, unadorned false-front facade. Photos viewed: dark wood false front, belfry tower front, hillside.

## Match decision

REASSIGNED: top b3c54524 314.3m2 merged hillside complex rejected; chosen cbc57654 (23.2m, 118.9m2 rotated rectangle) still ~2x 59m2 hall, sculpted within, identity held.
Anchor = footprint ring vertex-mean (-112.2537542, 40.370293225), never the NRHP point [-112.253658283, 40.37005812000007].
Footprint 118.9 m2, dist 23.2 m, score 16.8, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: clapboard palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.4 m, total 10.2 m. Eave 6.4m two stories+basement, ridge 8.6, belfry 10.2 from photos; Overture ML 4.5 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Dark wood false front + clapboard tone, belfry rebuilt open/solid on ridge near front with posts/rails/pyramid cap, corrugated roof retained, concrete basement jail windows + entrance enlarged. Too-big identity held.

## Judge reviews

# Independent judge — 83003193 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 3/2/2/2/2 = 2.20
Verdict: HELD
Largest discrepancy: False front reads in opposite render but belfry is broken/flat, dark clapboard reads beige and basement jail windows/entrance are weak.
footprintProblem: too-big (reassigned, 118.9 m2 vs c.59 m2 hall; unsure-match)

Fix instructions: Verify/shrink to 26x24 ft hall; dark wood false front, solid belfry on ridge near front, corrugated roof and concrete basement jail windows.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Dark false front reads but belfry squat/broken and basement jail windows weak
footprintProblem: too-big (reassigned, 118.9 m2 vs c.59 m2 hall; unsure-match)
Regression check / justification: Regression: bowtie windows, belfry grounded but silhouette squat. Too-big/unsure trace, HELD.
