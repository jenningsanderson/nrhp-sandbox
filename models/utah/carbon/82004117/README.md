---
nrhp_ref: 82004117
name: Topolovec Farmstead
state: utah
county: carbon
city: Spring Glen
address: Main St.
gers_id: bc6c5196-e80c-4ddd-9e65-c97bfd6910c2
overture_version: 1
status: held
lon: -110.85323835
lat: 39.657366499999995
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004117.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004117.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004117
anchor:
  lon: -110.85323835
  lat: 39.657366499999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cea387469cb65bc06b0da5f622d44340e6d484a39ab65bc06b0da5f622d443401c7519a39ab65bc0feee1d3526d443409803f3469cb65bc0feee1d3526d44340cea387469cb65bc06b0da5f622d44340
  bbox:
  - -110.8532884
  - 39.657317
  - -110.8531883
  - 39.657416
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
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 82004117 — Topolovec Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Topolovec Farmstead main house: 2.5-story hip-roof shingled frame house, symmetrical front with projecting center porch, center second floor projects breaking roofline with center hipped dormer, patterned shingle second story (diamond/circular/imbricate, flared base), stuccoed first story, porch partly removed/stuccoed 1939. Other farmstead buildings (second house, barn, outbuildings) NOT modelled. Photos pp.1-4 viewed.

## Match decision

Top candidate score 39.9, 0.1 m, 93.8 m2 8.6x10.9 m main house; adjacent 88391116 (107 m2) likely second house. Identity held as farmstead complex-part.
Anchor = footprint ring vertex-mean (-110.85323835, 39.657366499999995), never the NRHP
point [-110.85325802099999, 39.65741696600003]. Footprint 93.8 m2, dist 0.1 m,
score 39.9, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 6.6 m, total 9.4 m. Eave 6.6/hip top 9.4 m 2.5 stories from photos; Overture height 3.11 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: center projecting second floor enlarged breaking eave with hipped dormer, projecting center porch enlarged with posts/rail/steps, patterned-shingle upper story (dark banding) over stucco first story, regular tall windows enlarged; farmstead complex-part noted. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 82004117 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 3/5

Final scores: 3/3/2/2/3 = 2.60
Verdict: HELD
Largest discrepancy: Center projecting second floor/hipped dormer and front porch/balcony are token-sized; patterned-shingle vs stucco stories do not read.
footprintProblem: unsure-match

Fix instructions: Enlarge center projection breaking eave with hipped dormer, projecting center porch, flared patterned-shingle upper story over stucco first story, regular tall windows; note farmstead complex-part.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Center projection/hipped dormer and shingle-vs-stucco banding now read, but roof geometry shows broken shards and the center porch remains token; farmstead complex-part.
footprintProblem: unsure-match
Regression check: REGRESSION FLAG: stage-5 added broken/shard roof planes around the center projection vs cleaner stage-3 hip, even though features improved; window rhythm itself stays regular.
