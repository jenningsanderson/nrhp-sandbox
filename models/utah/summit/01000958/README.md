---
nrhp_ref: 01000958
name: Beech, Thomas and Jane, House
state: utah
county: summit
city: Coalville
address: 47 West 50 South
gers_id: af191a6f-4224-49e9-adbc-3423077792c0
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.3984914
lat: 40.91488935
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000958.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000958.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000958
anchor:
  lon: -111.3984914
  lat: 40.91488935
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000120c31a880d95bc0f1170edf1d7544402e92d15c82d95bc045a6d7c11c75444076d1a11d81d95bc0655b615518754440064da6657fd95bc04051346a19754440120c31a880d95bc0f1170edf1d754440
  bbox:
  - -111.3985817
  - 40.9148051
  - -111.3984007
  - 40.9149741
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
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
# Beech, Thomas and Jane, House (01000958)

## Evidence
2-story stuccoed brick Victorian Eclectic cross-wing c.1900; cross gable to street, semi-octagonal bay on front gable, truncated front porch with enclosed room above (1952), 1-story rear ell, steep roof, brick chimneys, 2-over-2 windows (Section 7 + photos 1-6).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Duplicate claim: candidate 0 (7826c432, score 25.0, 15.0 m) is also Boyden House candidate 0 with a stronger score/distance (36.3, 3.7 m) and is assigned there; Beech is assigned the other large house footprint NE of the shared NRHP point, candidate 5 (af191a6f, 155.5 m2, 32.7 m), whose rectangular envelope fits the cross-wing + rear ell. Both houses list 47 W (50 South vs Center St) with near-identical NRHP points, so identity is held.
Chosen footprint: GERS af191a6f-4224-49e9-adbc-3423077792c0 (Overture 2026-12-16.0, version
1), area 155.5 m2, candidate score 7.3, distance 32.7 m.
Anchor is the footprint ring vertex-mean (-111.39849140, 40.91488935),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.2 m, total
9.6 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain stucco texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
semi-octagonal bay rebuilt full-scale 2-story with upper window/trim; porch widened on 5 posts; chimneys to scale; rear/side bay rhythm completed. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Beech, Thomas and Jane, House (01000958). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unresolved: assigned footprint is candidate 5 (32.7 m, score 7.3) after the shared candidate went to Boyden House; semi-octagonal front bay also barely reads.
footprintProblem: unsure-match
Regression check: Bay rhythm regular; porch open below enclosed upper room as documented; no floating geometry; chimneys full scale but thin.
Justification: Cross-wing massing, steep roof, stucco walls and porch/enclosed-room stack match Section 7/photo, but cache does not prove this footprint is Beech rather than the neighbouring 47 W house, so identity-held stays HELD.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.92, 0.9, 0.84), roof (0.55, 0.57, 0.58), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unresolved: cache does not prove this footprint is Beech rather than the neighbouring 47 W house (shared candidate went to Boyden House); semi-octagonal bay still barely reads at az140.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: rear-ell/side bay rhythm completed and regular, porch widened; no floating geometry or irregular-window regression (az140 dark porch panel is painter overlap).
Justification: Cross-wing massing, steep roof, stucco palette and porch/enclosed-room stack match Section 7/photo, but identity-held stays HELD.
