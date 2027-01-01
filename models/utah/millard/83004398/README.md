---
nrhp_ref: '83004398'
name: Thuesen-Petersen House
state: utah
county: millard
city: Scipio
address: 260 W. Center St.
gers_id: 9689af32-890c-483c-8bab-6b7b68fa0c6d
overture_version: 2
status: held
lon: -112.104319975
lat: 39.2415095
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004398.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004398.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004398
anchor:
  lon: -112.104319975
  lat: 39.2415095
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005fdb91a0ae065cc0ad0f90d4e79e4340ba185ea4ab065cc0543a58ffe79e43406d4d04bbab065cc0b11c7cbceb9e434047b0ccb6ae065cc00af2b391eb9e43405fdb91a0ae065cc0ad0f90d4e79e4340
  bbox:
  - -112.1044137
  - 39.2414499
  - -112.1042262
  - 39.2415691
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 83004398 — Thuesen-Petersen House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Type IV pair house indented facade porch, locally fired yellow brick common bond, originally one story straight gable, distinctive second story added 1887 as gabled room over each of three bays, paired stove chimneys ridge, Greek Revival/Victorian mix. NPS Text Sec.7 + Photos viewed.

## Match decision

Point-in-footprint score 90, 198.3m2; strong match.
Anchor = footprint ring vertex-mean (-112.104319975, 39.2415095), never the NRHP point [-112.10424698199995, 39.24156527000008].
Footprint 198.3 m2, dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.2 m, total 8.8 m. Eave 6.2m two stories, gable ridges 8.8 from photos; Overture ML 5.5 approx.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Two-story porch columns + balcony slab/rail in indented facade, regular tall sash in gaps, warmer yellow brick; paired stove chimneys retained.

## Judge reviews

# Independent judge — 83004398 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Triple-gabled second-story-over-three-bays mass is the strongest here, but indented facade porch lacks balcony/columns and yellow brick/windows are muted.
footprintProblem: none

Fix instructions: Add two-story porch columns, balcony rail and paired stove chimneys; regular tall sash and warmer yellow-brick tone.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Triple-gable mass and indented porch/balcony read, but sash are bowties and yellow brick flat/saturated
footprintProblem: none
Regression check / justification: Regression: windows regular in placement but bowtie, columns grounded, silhouette strong, no overlaps. Closest Millard model, still under mean bar.
