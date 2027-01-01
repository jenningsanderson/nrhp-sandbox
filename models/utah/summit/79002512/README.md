---
nrhp_ref: 79002512
name: St. Mary Of The Assumption Church and School
state: utah
county: summit
city: Park City
address: 121 Park Ave.
gers_id: af047419-5324-4a16-a4ec-f898a72918a1
overture_version: 3
status: finished
held_reason: null
identity_held: false
lon: -111.49492158
lat: 40.63999835
eave_height_m: 6.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002512.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002512.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002512
anchor:
  lon: -111.49492158
  lat: 40.63999835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000061325530aadf5bc0e144f46beb51444043ff0417abdf5bc0d3009475ee5144405fd8f566afdf5bc093799a82eb514440b3abda7faedf5bc0a1bdfa78e851444061325530aadf5bc0e144f46beb514440
  bbox:
  - -111.4950807
  - 40.639907
  - -111.4947625
  - 40.6400897
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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
# St. Mary Of The Assumption Church and School (79002512)

## Evidence
Buff limestone church + school, each 33x60 ft with 10 ft walls, steep roofs; church 1 story+attic with stone Gothic arch entrance, 9-over-9 windows, attic windows, small bell tower with cross; school 2-story, central entrance, 2-over-2 windows, dormers (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidates 0+1 both accepted: candidate 0 named Saint Mary's Old Town Chapel (274.0 m2); the nomination describes two 33x60 ft stone buildings side by side connected at the rear, so the adjacent candidate 1 (193.1 m2) is modelled as the school. Both GERS ids recorded; no duplicate claim.
Chosen footprint: GERS af047419-5324-4a16-a4ec-f898a72918a1 (Overture 2026-12-16.0, version
3), area 274.0 m2, candidate score 45.1, distance 7.6 m.
Anchor is the footprint ring vertex-mean (-111.49492158, 40.63999835),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref (plus the school footprint recorded in sculpt.py FOOTPRINTS).
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.4 m, total
10.4 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain stone texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
both blocks shrunk to documented 33x60 ft within traces; dense 9-over-9/2-over-2 rhythms, attic windows and school dormers added; bell tower/cross to scale.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for St. Mary Of The Assumption Church and School (79002512). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3.5/2.5/3/3/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Openings too sparse: church/school 9-over-9 and 2-over-2 rhythms, attic windows and dormers barely read; roofs are oversized dark planes.
footprintProblem: none
Regression check: Two steep-roofed stone blocks and small bell tower/cross full scale; Gothic entrance small; no floating parts.
Justification: Twin 33x60 ft buff-limestone blocks are correctly paired, but facade openings and roof proportion are too coarse.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.79, 0.73, 0.61), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Roofs remain oversized dark planes and bell tower/cross are small against both blocks.
footprintProblem: none
Regression check: Stage 5 vs 3: both blocks shrunk toward documented 33x60 ft, dense 9-over-9/2-over-2 rhythms, attic windows and school dormers added; regular rhythm, no regression.
Justification: Buff limestone church + school, steep roofs, Gothic entry, dormers and bell tower read as documented pair.
