---
nrhp_ref: 82004162
name: Boyden, John, House
state: utah
county: summit
city: Coalville
address: 47 W. Center St.
gers_id: 7826c432-6c98-44c7-b32f-5763d71969bd
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.3990378
lat: 40.91469825
eave_height_m: 6.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004162
anchor:
  lon: -111.3990378
  lat: 40.91469825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007e479e3589d95bc0cade52ce17754440479e35898bd95bc0ad6fbb2b16754440e9afa1e58ad95bc067f73f1b14754440723a24108ad95bc00dac3eb214754440602ef36789d95bc0263cfc9012754440ba4e7ee687d95bc00232cfa5137544407e479e3589d95bc0cade52ce17754440
  bbox:
  - -111.3991416
  - 40.9146291
  - -111.3989197
  - 40.914789
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Boyden, John, House (82004162)

## Evidence
1860s temple-form core expanded to 2-story brick Victorian, irregular L plan, projecting gable facade + side wing, square tower with pyramid roof, steep gables, bracketed bay windows north/east, stone arches with keystones, later porch (Section 7 + east-facade photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted (7826c432, score 36.3, 3.7 m, 168.7 m2) but identity held: the same footprint is Beech House candidate 0 and both houses share address number 47 W and near-identical NRHP points; the stronger Boyden score/distance and L-plan notch assign it here, Beech to candidate 5 of its list.
Chosen footprint: GERS 7826c432-6c98-44c7-b32f-5763d71969bd (Overture 2026-12-16.0, version
5), area 168.7 m2, candidate score 36.3, distance 3.7 m.
Anchor is the footprint ring vertex-mean (-111.39903780, 40.91469825),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.4 m, total
10.0 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain brick texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
square tower raised/enlarged with pyramid roof; front and east bracketed bays rebuilt 2-story with trim; porch enlarged. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Boyden, John, House (82004162). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unresolved (shared 47 W point/footprint claim with Beech); square tower with pyramid roof and bracketed bay windows do not read clearly.
footprintProblem: unsure-match
Regression check: Steep gables and L-plan present; arched windows regular but overly Gothic; porch open/small; no floating parts.
Justification: Brick Victorian massing matches east-facade photo in outline, but tower/bays are weak and cache does not prove identity.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.48, 0.24, 0.18), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unresolved in shared 47 W claim with Beech; bracketed bay reads as one oversized dark window at az140.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: square tower/pyramid roof raised, front/east bays rebuilt 2-story, porch enlarged; arched rhythm regular, no regression.
Justification: Brick Victorian massing, projecting gable, tower and bays match photo/Section 7, but identity-held stays HELD.
