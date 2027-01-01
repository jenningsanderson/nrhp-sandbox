---
nrhp_ref: '85000809'
name: Hinckley High School Gymnasium
state: utah
county: millard
city: Hinckley
address: Off US 5/50
gers_id: 54611610-f85e-411b-8778-f2a9d89f15da
overture_version: 5
status: held
lon: -112.66939771666667
lat: 39.3261368
eave_height_m: 7.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000809.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000809.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000809
anchor:
  lon: -112.66939771666667
  lat: 39.3261368
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005281ee26d32a5cc0ff31be79bba943403b3f202bd32a5cc0fc61951cc1a9434085f29947d92a5cc02ce63114c1a9434085f29947d92a5cc050f05effbfa943408bafd1cdd92a5cc050f05effbfa943406d510bcad92a5cc02fb65a71bba943405281ee26d32a5cc0ff31be79bba94340
  bbox:
  - -112.6695437
  - 39.3260328
  - -112.6691377
  - 39.3262058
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

# 85000809 — Hinckley High School Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1930s Art Deco brick high school gymnasium, 2-story central block low-pitched gable roof, small 1-story flat entrance portico front, 2-story flat rear extension, low concrete-capped parapet, stepped pilasters breaking parapet, narrow window strips between low-relief piers. NPS Text Sec.7 + Photos viewed.

## Match decision

Nearest 10.0m score 30.0, 653.1m2; convergence: Academy candidate 5e743fec rejected here (separate record north), this trace south is gymnasium. Identity held (score<34, <=25m convergence). Dup-GERS flagged vs Millard Academy.
Anchor = footprint ring vertex-mean (-112.66939771666667, 39.3261368), never the NRHP point [-112.66904832399996, 39.32620379300005].
Footprint 653.1 m2, dist 10.0 m, score 30.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 7.8 m, total 9.6 m. Eave 7.8m, ridge 9.6 from photos; Overture height 8.7 approx total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Stepped pilasters slimmed, brick-toned, stepped caps breaking parapet; central flat entrance portico enlarged; narrow window strips densified between piers. Identity held.

## Judge reviews

# Independent judge — 85000809 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Art Deco stepped pilasters become exaggerated brown posts, west gable/parapet and entrance portico hierarchy are weak, window strips sparse.
footprintProblem: unsure-match (nearest 10.0 m, score 30.0 <34)

Fix instructions: Verify identity; integrate stepped pilasters in brick tone breaking parapet, central flat portico, narrow window strips between low-relief piers.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Stepped pilasters read as posts along roof edge; entrance portico is an awning, window strips sparse
footprintProblem: unsure-match (nearest 10.0 m, score 30.0 <34)
Regression check / justification: Regression: bowtie narrow windows, flat/low roof ok, no float. Identity unproven, HELD.
