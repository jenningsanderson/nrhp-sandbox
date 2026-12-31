---
nrhp_ref: '95001431'
name: Deseret Relief Society Hall
state: utah
county: millard
city: Deseret
address: 4365 S. 4000 W.
gers_id: 0fa09d93-0aca-4f2c-a2d9-17e889123e75
overture_version: 5
status: held
lon: -112.65310304999998
lat: 39.28994281666667
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001431.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001431.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001431
anchor:
  lon: -112.65310304999998
  lat: 39.28994281666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000020f69dbacd295cc04a01b38c1ea5434020f69dbacd295cc08d8c1f741aa543405c76e338cb295cc08d8c1f741aa543405c76e338cb295cc0a3c27d891da54340d9637d5ecc295cc00f03a7881da54340a3c3e85ecc295cc04a01b38c1ea5434020f69dbacd295cc04a01b38c1ea54340
  bbox:
  - -112.6531817
  - 39.2898698
  - -112.6530287
  - 39.2899948
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: unsure-match
---

# 95001431 — Deseret Relief Society Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Modest wood-frame Victorian Eclectic Relief Society Hall, stone foundation, entrance porch west gable end cornice returns + Queen Anne lathe-turned columns spindled brackets, paneled door transom flanked windows, three windows each side, rear double doors, simple gable roof narrow cornice. NPS Text Sec.7 + Photos viewed.

## Match decision

Nearest 22.7m score 17.3, 161.5m2 13x14m; <=25m size/address convergence, identity held. Larger 534m2 candidate rejected as church/complex south.
Anchor = footprint ring vertex-mean (-112.65310304999998, 39.28994281666667), never the NRHP point [-112.65282367099996, 39.289944638000065].
Footprint 161.5 m2, dist 22.7 m, score 17.3, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: clapboard palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 4.4 m, total 7.4 m. Eave 4.4m, ridge 7.4 from photos; Overture ML 4.0 approx eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Unverified chimney removed, turned porch columns + spindled brackets/rail, cornice returns, paneled door/transom flanked by windows, three-window side rhythm densified, rear double doors. Identity held.

## Judge reviews

# Independent judge — 95001431 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Gable hall and west porch read, but Queen Anne turned columns/spindled brackets, cornice returns and three-window side rhythm are simplified; chimney unverified.
footprintProblem: unsure-match (nearest 22.7 m, score 17.3 <34)

Fix instructions: Verify identity/chimney; add porch columns/brackets, paneled door/transom flanked by windows, three regular side windows and rear double doors.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Porch/columns read opposite but roof oversize/steep vs photo and side rhythm bowtie
footprintProblem: unsure-match (nearest 22.7 m, score 17.3 <34)
Regression check / justification: Regression: bowtie windows, no float, cornice returns weak. Identity unproven, HELD.
