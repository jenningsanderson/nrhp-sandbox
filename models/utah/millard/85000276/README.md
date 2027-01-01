---
nrhp_ref: '85000276'
name: Meadow Tithing Granary
state: utah
county: millard
city: Meadow
address: Off U.S. 91
gers_id: 8b41f435-a2ff-4031-9f6d-1dfa1416c0e5
overture_version: 5
status: held
lon: -112.41248615
lat: 38.8869548
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000276
anchor:
  lon: -112.41248615
  lat: 38.8869548
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000d045ceb661a5cc066eb2aee897143400d045ceb661a5cc0561c188a85714340ba22426d651a5cc0561c188a85714340ba22426d651a5cc066eb2aee897143400d045ceb661a5cc066eb2aee89714340
  bbox:
  - -112.4125317
  - 38.8868878
  - -112.4124406
  - 38.8870218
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
footprint_problem: too-big
---

# 85000276 — Meadow Tithing Granary

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1.5-story frame square tithing granary, gable roof, exposed balloon frame 'inside out' horizontal siding, door centered east gable end with loft door above, gable ends horizontal boards; moved to NW corner of lot, skewed orientation. NPS Text Sec.7 + Photos viewed.

## Match decision

REASSIGNED: top 7fe2acb8 252.5m2 19x19m rejected as lot/merged trace; chosen 8b41f435 (28.0m, 116.9m2) nearer square granary scale, still larger than building. Identity held.
Anchor = footprint ring vertex-mean (-112.41248615, 38.8869548), never the NRHP point [-112.41256302299996, 38.886636690000046].
Footprint 116.9 m2, dist 28.0 m, score 12.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: clapboard palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 3.6 m, total 6.2 m. Eave 3.6m, ridge 6.2 from photos; Overture ML 3.2 approx eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Weathered horizontal-board tone + banding, exposed balloon-frame studs all elevations, centred east door with solid loft-door panel (broken door triangles fixed). Footprint still larger than granary / identity held.

## Judge reviews

# Independent judge — 85000276 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 3/2/2/2/2 = 2.20
Verdict: HELD
Largest discrepancy: Smooth beige box loses exposed balloon-frame/inside-out siding; loft door is broken triangles and footprint is larger than the square granary.
footprintProblem: too-big (reassigned, 28.0 m, 116.9 m2, score 12.0; unsure-match)

Fix instructions: Verify/shrink to granary scale and skewed orientation; weathered horizontal boards, exposed framing, centred east door with solid loft door above.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Exposed studs/banding improved but loft door is a bowtie and footprint larger than square granary
footprintProblem: too-big (reassigned, 28.0 m, 116.9 m2, score 12.0; unsure-match)
Regression check / justification: Regression: bowtie loft, no float, gable silhouette ok. Too-big/unsure trace, HELD.
