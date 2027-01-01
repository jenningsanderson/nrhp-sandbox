---
nrhp_ref: '85000263'
name: Kanosh Tithing Office
state: utah
county: millard
city: Kanosh
address: Off U.S. 91
gers_id: 622a74a7-176e-454e-9adc-18d76318592a
overture_version: 2
status: held
lon: -112.43708683333334
lat: 38.80233031666666
eave_height_m: 5.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000263
anchor:
  lon: -112.43708683333334
  lat: 38.80233031666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000022f2a7d7f71b5cc0efc9c342ad6643408d60e3faf71b5cc08b27710cb7664340b6bfb33dfa1b5cc02bf125f9b6664340f1643733fa1b5cc080290307b46643408050cd9bf91b5cc0fda60b0cb4664340da3c0e83f91b5cc07851aa33ad66434022f2a7d7f71b5cc0efc9c342ad664340
  bbox:
  - -112.4371485
  - 38.8021607
  - -112.4370021
  - 38.8024612
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: merged
---

# 85000263 — Kanosh Tithing Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1.5-story rectangular brick Greek Revival temple-form tithing office, gable roof stone foundation, boxed cornice returns gable end, door centered gable end flanked single 6/6 window, upper gable window. Photo viewed: brick gable facade door+window, white lintels, cornice returns.

## Match decision

Point-in-footprint score 90 but 323.3m2 trace is L-shaped merged row (north block + south strip); temple-form sculpted in north block, identity held. Dup candidate 84705401 rejected here as George Hotel T-plan.
Anchor = footprint ring vertex-mean (-112.43708683333334, 38.80233031666666), never the NRHP point [-112.43703426099995, 38.802175626000064].
Footprint 323.3 m2, dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.0 m, total 8.0 m. Eave 5.0m, ridge 8.0 from photo; Overture ML 3.3 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Undocumented chimney removed, brick reddened, white lintel strips + boxed cornice returns, centred door flanked by 6/6 + upper gable window retained, side rhythm densified. Merged-trace identity held.

## Judge reviews

# Independent judge — 85000263 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 4/3/3/2/2 = 2.80
Verdict: HELD
Largest discrepancy: Temple-form gable/door/window read, but brick reads beige-grey, an undocumented chimney appears, and model occupies only part of merged L trace.
footprintProblem: merged (323.3 m2 L-shaped merged row; temple block sculpted within)

Fix instructions: Remove/verify chimney, redden brick with white lintels/cornice returns, centre door flanked by 6/6 window with upper gable window; re-root to temple block only.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Temple-form door/window/cornice returns read, but model occupies only part of merged L trace
footprintProblem: merged (323.3 m2 L-shaped merged row; temple block sculpted within)
Regression check / justification: Regression: bowtie windows, undocumented chimney removed, gable silhouette ok. Merged trace, HELD.
