---
nrhp_ref: 84002238
name: Barrett, Richard, House
state: utah
county: summit
city: Park City
address: 36 Prospect Ave.
gers_id: 136ad3d6-05e1-48de-88f0-b4c7be863e0a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49377897
lat: 40.63900987
eave_height_m: 3.9
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002238.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002238.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002238
anchor:
  lon: -111.49377897
  lat: 40.63900987
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d641b9c898df5bc092448a5ccb5144401659219b9adf5bc0a98020e5cc514440ecd6d75f9bdf5bc03f8ee6c8ca514440f9a1d28899df5bc0e690d442c9514440d641b9c898df5bc092448a5ccb514440
  bbox:
  - -111.4938583
  - 40.6389545
  - -111.4937002
  - 40.6390654
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Barrett, Richard, House (84002238)

## Evidence
1-story T/L cottage c.1883 oriented east, laterally expanded south extension, two porches, 2 windows in east gable end of cross-wing, door + window on east stem, 2-over-2 sash (Section 7 + east-facade photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted (136ad3d6, score 34.7, 5.3 m) but identity held: margin only 3.4 over a row of near-identical 87 m2 cottages.
Chosen footprint: GERS 136ad3d6-05e1-48de-88f0-b4c7be863e0a (Overture 2026-12-16.0, version
1), area 87.2 m2, candidate score 34.7, distance 5.3 m.
Anchor is the footprint ring vertex-mean (-111.49377897, 40.63900987),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.9 m, total
7.0 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
two east gable windows (duplicate overlay roofs removed in regression pass), second porch added, blank walls given regular rhythm. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Barrett, Richard, House (84002238). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 2.5/2.5/2.5/3/2.5 = 2.60
Verdict: HELD
Largest discrepancy: Identity unresolved (margin 3.4 over identical cottages); overlapping/floating roof planes and blank walls, two porches and east gable windows barely read.
footprintProblem: unsure-match
Regression check: Cross-wing gable present; openings sparse; white roof hole/overhang planes are geometry defects, not painter artifacts.
Justification: T/L cottage outline only; roof geometry and facade order need rebuild and identity is unproven.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.92, 0.9, 0.84), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3/3.5/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unresolved among identical cottages; roof planes still overlap over the T/L plan.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: two east gable windows, second porch and regular wall rhythm added, duplicate overlay roofs removed; no regression.
Justification: Two porches, east gable windows and 2-over-2 rhythm match photo/Section 7, but identity-held stays HELD.
