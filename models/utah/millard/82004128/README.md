---
nrhp_ref: '82004128'
name: Quarnberg, Peter, House
state: utah
county: millard
city: Scipio
address: Off UT 63
gers_id: 7406f177-1fbb-4bb1-be05-a4806926c97d
overture_version: 2
status: held
lon: -112.1056733
lat: 39.24310665
eave_height_m: 5.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004128.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004128.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004128
anchor:
  lon: -112.1056733
  lat: 39.24310665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fbb1497ec4065cc0de8c3ff61f9f4340487da367c4065cc04bf37d271c9f4340c0159a35c2065cc0cea387461c9f4340734a404cc2065cc0613d4915209f4340fbb1497ec4065cc0de8c3ff61f9f4340
  bbox:
  - -112.105743
  - 39.2430467
  - -112.1056036
  - 39.2431666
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

# 82004128 — Quarnberg, Peter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1900 1.5-story irregular yellow brick Queen Anne, stone foundation, multi-gable roof, cross gable E-W, small one-story south wing + hip wing west, NE entrance porch + south porch, square east bay hip cap, diamond shingles pediment, dark red brick quoins/shouldered arches/panels, paired windows. NPS Text Sec.7 + Photos viewed.

## Match decision

REASSIGNED: top add8abf6 33.4m2 and 82.7m2 candidates rejected as outbuilding/partial; chosen 7406f177 (55.2m east, 148.6m2 12x13m) at published 105 W 100 South coords 39.24333,-112.10556, size/plan convergence. Identity held.
Anchor = footprint ring vertex-mean (-112.1056733, 39.24310665), never the NRHP point [-112.10624202999998, 39.24316828700006].
Footprint 148.6 m2, dist 55.2 m, score 0.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.2 m, total 8.4 m. Eave 5.2m, ridge 8.4 from photos; Overture ML 3.4 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Warmer yellow-brick tone, red quoins thinned/segmented (no brown pillar), east square bay enlarged with hip cap + paired glazing, porch rail, red arch band. Identity held.

## Judge reviews

# Independent judge — 82004128 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Multi-gable/porch mass reads but yellow brick reads beige, red quoins become a brown pillar, and east square bay/diamond-shingle pediment are weak.
footprintProblem: unsure-match (reassigned, 55.2 m, score 0.0)

Fix instructions: Verify footprint identity; warm yellow-brick tone, thin red quoins/arches, enlarge east bay with hip cap, porches and paired windows.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: East square bay/diamond pediment weak; opposite elevation blank; yellow/red contrast oversimplified
footprintProblem: unsure-match (reassigned, 55.2 m, score 0.0)
Regression check / justification: Regression: bowtie windows, quoins segmented, no float, multi-gable silhouette ok. Identity unproven, HELD.
