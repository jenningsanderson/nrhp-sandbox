---
nrhp_ref: 78002697
name: Park City Miner's Hospital
state: utah
county: summit
city: Park City
address: Off UT 97
gers_id: ea5e0229-d9eb-476c-ab45-e2fc835404fe
overture_version: 3
status: finished
held_reason: null
identity_held: false
lon: -111.50317627
lat: 40.6533999
eave_height_m: 7.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002697.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002697.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002697
anchor:
  lon: -111.50317627
  lat: 40.6533999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f7fd405e34e05bc007f5e3e59f534440b1b3d77132e05bc06cfcd357a153444081a268d432e05bc024a6fa84a25344408d50227832e05bc0d003c4c9a25344406389bd0633e05bc04da9a67fa453444057db036333e05bc0a04bdd3aa453444021ae9cbd33e05bc011018750a553444068f805aa35e05bc041b96ddfa3534440b5673b4b35e05bc018ca2ebda2534440df420d9535e05bc0b965d185a2534440afef1efb34e05bc0d251b3aca053444086144db134e05bc0c575e7e4a0534440f7fd405e34e05bc007f5e3e59f534440
  bbox:
  - -111.5032754
  - 40.6533172
  - -111.5030789
  - 40.6534825
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Park City Miner's Hospital (78002697)

## Evidence
1904 two-story red brick hospital, central projecting entry bay, full-front veranda with turned-spindle band, tall narrow windows (segmental arches below, flat tops above), large tin hip roof with splayed eaves and brackets, hipped dormers on three sides, north addition, inscribed plaque (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 explicitly rejected: named Shadow Ridge Resort at the original Nelson Hill site. The building was moved in Oct 1979 to City Park, 1354 Park Ave; reassigned to the Overture footprint named 'Miners Hospital Community Center' (ea5e0229) at that site.
Chosen footprint: GERS ea5e0229-d9eb-476c-ab45-e2fc835404fe (Overture 2026-12-16.0, version
3), area 190.2 m2, from the local Overture dump (named footprint, not in the candidate list).
Anchor is the footprint ring vertex-mean (-111.50317627, 40.65339990),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 7.8 m, total
11.0 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain brick texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
veranda given one continuous roof plane, dense turned-spindle band and brackets on 10 posts; hipped dormers enlarged on three sides.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Park City Miner's Hospital (78002697). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Full-front veranda roof is fragmented into separate sloped panels and the turned-spindle band is absent; porch reads as a lean-to, not the documented veranda.
footprintProblem: none
Regression check: Open porch on posts; tall windows regular, arched below/flat above; hipped dormers small; no floating parts.
Justification: Red brick, hip roof, central bay and window rhythm are close; veranda execution keeps it just below the bar.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.48, 0.24, 0.18), roof (0.45, 0.3, 0.24), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 4/3.5/4/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Tin hip roof palette is brown rather than pale tin and plaque is absent.
footprintProblem: none
Regression check: Stage 5 vs 3: veranda roof is one continuous plane with dense spindle band/brackets on posts, hipped dormers enlarged on three sides; no regression.
Justification: Red-brick 2-story massing, central entry bay, full-front veranda and tall arched/flat windows match photo/Section 7.
