---
nrhp_ref: 786541
name: McPolin Farmstead
state: utah
county: summit
city: Park City
address: UT 224
gers_id: d16f7b10-c0cf-443c-aaa6-d9106628216f
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.5272238
lat: 40.67722835
eave_height_m: 6.8
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000155
anchor:
  lon: -111.5272238
  lat: 40.67722835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dcce0880bbe15bc0fec0b057b3564440e6fd24e3bde15bc050b9d3e7b45644404487c091c0e15bc0906b9e7eab5644403958a42ebee15bc03e737beea9564440dcce0880bbe15bc0fec0b057b3564440
  bbox:
  - -111.5273785
  - 40.6770609
  - -111.5270691
  - 40.6773958
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# McPolin Farmstead (03000155)

## Evidence
Improvement-Era dairy barn: 2 levels + basement, sandstone foundation, vertical board-and-batten, large gambrel roof with overhanging N/S gables, two cupolas dividing the ridgeline in thirds, sliding + hay doors, 1954 west gable addition and north milking-parlor wings (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: named 'McPolin Barn', score 107.2, point-in-footprint. The barn is the principal resource; other farmstead buildings are not modelled.
Chosen footprint: GERS d16f7b10-c0cf-443c-aaa6-d9106628216f (Overture 2026-12-16.0, version
1), area 463.4 m2, candidate score 107.2, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.52722380, 40.67722835),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.8 m, total
11.5 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
cupolas rebuilt as solid capped volumes seated on the gambrel ridge at the thirds, with louver-dark faces, trim cap and finial; sliding/hay doors and battens added.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for McPolin Farmstead (03000155). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3.5/3/2.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: Two signature cupolas dividing the ridgeline in thirds render as pale holes/bowties in the gambrel roof, not as capped cupolas.
footprintProblem: none
Regression check: Gambrel silhouette and side wings full scale; small windows regular; cupola failure is geometry/material, not painter X-artifact alone.
Justification: Named footprint and barn massing/wings are convincing, but the defining cupolas are broken, holding features below the bar.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.92, 0.9, 0.84), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Cupolas are oversized/dormer-like on the gambrel ridge and board-and-batten texture is only palette-deep.
footprintProblem: none
Regression check: Stage 5 vs 3: pale bowtie cupola holes replaced by solid capped volumes at the ridge thirds; sliding/hay doors added, bay rhythm regular, no regression.
Justification: Gambrel massing, white board walls, dark roof, two ridge cupolas and barn doors match Section 7/photo well enough to pass.
