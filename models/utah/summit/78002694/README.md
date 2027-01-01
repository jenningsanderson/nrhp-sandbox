---
nrhp_ref: 78002694
name: Summit County Courthouse
state: utah
county: summit
city: Coalville
address: Main St.
gers_id: 3d8a9714-f1d2-4550-a8a8-5996ab04a38b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.39879085
lat: 40.91819312
eave_height_m: 10.5
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002694.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002694.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002694
anchor:
  lon: -111.39879085
  lat: 40.91819312
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000006a34b91883d95bc0e4fed9458775444036a330397fd95bc036678ef68975444094ea4ceb80d95bc0939f9e888f75444086e86bf184d95bc011853bbc8c75444015e5d2f885d95bc07b15191d907544400de8e0f489d95bc0a0f76b578d75444049ad41a987d95bc0d9fa33cd8575444000d52e5c8cd95bc034dcdb88827544407db4931c8bd95bc0e3a7716f7e754440c1429c3d86d95bc0a036aad381754440aaa4a9f985d95bc0fa2587f480754440f97e0f0382d95bc0ec8502b6837544406a34b91883d95bc0e4fed94587754440
  bbox:
  - -111.3991919
  - 40.917921
  - -111.3983901
  - 40.9184605
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Summit County Courthouse (78002694)

## Evidence
White sandstone, rock-faced coursed ashlar, 2.5-story rectangle, broad hip roof with central cross gable to west entry, segmental-arched entry arcade, stepped gable with volute buttresses and paired round-arched windows, dentilled cornice, south square tower with pyramidal roof and gabled dormers (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: named Summit County Courthouse, score 62.1, 2.9 m. Trace (1928.6 m2) is merged with modern additions; the documented 1903-04 building is modelled within it, not filling the trace.
Chosen footprint: GERS 3d8a9714-f1d2-4550-a8a8-5996ab04a38b (Overture 2026-12-16.0, version
2), area 1928.6 m2, candidate score 62.1, distance 2.9 m.
Anchor is the footprint ring vertex-mean (-111.39879085, 40.91819312),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 10.5 m, total
16.5 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain ashlar texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
entry cross-gable lowered to hip eave with segmental arcade, volute buttresses, enlarged paired round-arched windows and stepped-gable trim; tower dormers rebuilt full-scale; dentil brackets added. Documented building modelled within merged trace.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Summit County Courthouse (78002694). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3/3/2.5/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: West entry cross-gable with stepped gable, volute buttresses, paired round-arched windows and segmental arcade does not read in either azimuth; south tower dormers are tiny.
footprintProblem: merged
Regression check: Tall windows regular; broad hip roof correct in outline; tower full scale; no floating parts.
Justification: White sandstone, hip roof and tower match, but the signature entry composition is missing/illegible and trace is merged with modern additions.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.86, 0.83, 0.75), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3/3.5/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Stepped-gable entry with volute buttresses/segmental arcade still fragments at az0 and does not read as the photo facade; merged trace.
footprintProblem: merged
Regression check: Stage 5 vs 3: entry cross-gable lowered, paired round-arched windows and tower dormers enlarged, dentils added; no window-rhythm regression, entry fragmentation persists.
Justification: White sandstone palette, broad hip roof, south tower and arched windows are present, but signature entry remains illegible.
