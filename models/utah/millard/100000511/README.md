---
nrhp_ref: '100000511'
name: Callister, Thomas Clark and Millie, House
state: utah
county: millard
city: Fillmore
address: 155 S 100 E
gers_id: 876bcb75-3b29-495d-977e-2a7d29e2b469
overture_version: 2
status: held
lon: -112.32047850000001
lat: 38.9657565
eave_height_m: 5.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000511.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000511.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000511
anchor:
  lon: -112.32047850000001
  lat: 38.9657565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002fc37fba81145cc0f86d88f19a7b43402fc37fba81145cc048f8dedfa07b4340ec8502b683145cc048f8dedfa07b4340ec8502b683145cc0f86d88f19a7b43402fc37fba81145cc0f86d88f19a7b4340
  bbox:
  - -112.320539
  - 38.965666
  - -112.320418
  - 38.965847
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 100000511 — Callister, Thomas Clark and Millie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1896 1.5-story asymmetrical brick central-block-with-projecting-bays, sandstone rubble foundation, primary west facade with covered porch + octagonal gazebo, projecting gabled semi-octagonal bay, side-gabled core + front cross gable, segmental-arch 1/1 windows vine-pattern headers, rear dormer + c.1950s SE addition, kitchen wing chimney. NPS Text Sec.7 + embedded photos viewed.

## Match decision

Score 38.9 with margin, 1.1m, 209.5m2; strong match.
Anchor = footprint ring vertex-mean (-112.32047850000001, 38.9657565), never the NRHP point [-112.32054901099997, 38.965724945000034].
Footprint 209.5 m2, dist 1.1 m, score 38.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.4 m, total 8.4 m. Eave 5.4m, ridge 8.4 from photos; Overture ML 4.2 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Chimneys seated down into roof (no floating), enlarged octagonal gazebo + semi-octagonal bay glazing, regular segmental-arch windows with vine-header band, added rear dormer.

## Judge reviews

# Independent judge — 100000511 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: A chimney floats detached above the roof in the opposite-azimuth render; octagonal gazebo/bay and segmental-arch window rhythm under-read.
footprintProblem: none

Fix instructions: Seat chimney on kitchen wing, enlarge gazebo porch and semi-octagonal bay, add regular segmental-arch 1/1 windows with vine headers and rear dormer.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Octagonal gazebo/bay under-read and segmental-arch rhythm is sparse bowties on long red elevations
footprintProblem: none
Regression check / justification: Regression: chimney now seated (no float), bowtie windows, roof overlaps at dormers. Massing/material improved, openings below bar.
