---
nrhp_ref: '94001625'
name: Huntsman, Peter and Jessie, House
state: utah
county: millard
city: Fillmore
address: 155 W. Center
gers_id: af8594a6-267e-429a-823c-7d7b677af6ef
overture_version: 2
status: held
lon: -112.3280665
lat: 38.968621999999996
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001625
anchor:
  lon: -112.3280665
  lat: 38.968621999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000126bf12900155cc0984d8061f97b4340d1c952ebfd145cc0984d8061f97b4340d1c952ebfd145cc00de2033bfe7b4340126bf12900155cc00de2033bfe7b4340126bf12900155cc0984d8061f97b4340
  bbox:
  - -112.328135
  - 38.968548
  - -112.327998
  - 38.968696
publishable: false
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 2.0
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
footprint_problem: unsure-match
---

# 94001625 — Huntsman, Peter and Jessie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

c.1871 two-story central-passage red brick (now painted green) Federal/Classical, sandstone foundation, symmetrical north facade full-width two-story porch rebuilt c.1960, central doors flanked paired 6/6 windows lintels, side gables low roof, brick chimney each gable end, one-story rear addition c.1937. NPS Text Sec.7 + Photos viewed.

## Match decision

Nearest 13.8m score 26.2, 194m2; <=25m convergence address/size, identity held.
Anchor = footprint ring vertex-mean (-112.3280665, 38.968621999999996), never the NRHP point [-112.32797027899994, 38.96881772800003].
Footprint 194.0 m2, dist 13.8 m, score 26.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.4 m, total 8.8 m. Eave 6.4m, ridge 8.8 from photos; Overture ML 4.4 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Green painted-brick tone saturated, full-width two-story porch with deck/columns/rails both levels, paired 6/6 windows + lintel strips, gable-end chimneys seated. Identity held.

## Judge reviews

# Independent judge — 94001625 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 3/5

Final scores: 3/3/3/2/3 = 2.80
Verdict: HELD
Largest discrepancy: Two-story porch reads in opposite render, but green-painted brick reads beige and symmetrical paired 6/6 facade/central doors are sparse.
footprintProblem: unsure-match (nearest 13.8 m, score 26.2 <34)

Fix instructions: Verify identity; green painted-brick tone, full-width two-story porch with rail/columns, paired 6/6 windows with lintels, gable-end chimneys.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/2/2 = 2.40
Verdict: HELD
Largest discrepancy: Two-story porch reads opposite, but green is oversaturated flat and paired 6/6 facade sparse
footprintProblem: unsure-match (nearest 13.8 m, score 26.2 <34)
Regression check / justification: Regression: bowtie windows, porch columns grounded, silhouette ok. Identity unproven, HELD.
