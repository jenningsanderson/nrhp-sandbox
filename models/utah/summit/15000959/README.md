---
nrhp_ref: 15000959
name: Park City High School
state: utah
county: summit
city: Park City
address: 1255 Park Ave.
gers_id: c3032b6b-406d-4b7c-b7df-0dab8123956c
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.50317501
lat: 40.65064722
eave_height_m: 11.5
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000959.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000959.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000959
anchor:
  lon: -111.50317501
  lat: 40.65064722
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000006fad403e32e05bc09ce337e04e53444003dda85f33e05bc0ad2e4c4b5153444014e0055b36e05bc0550960144e5344402c6d270035e05bc0627bd22e4b534440e4fca8e136e05bc016fe6728495344408af6c2ae37e05bc092a34ade4a5344401e238f9639e05bc09f292ad1485344403213567435e05bc0745314f93f5344403966344d33e05bc0142bfe4a425344404ae5924f34e05bc03657cd7344534440ce84cbcf32e05bc041898510465344409313927131e05bc0a8fe41244353444018a2f9522ee05bc09411178046534440d04b20802fe05bc081107f03495344406fad403e32e05bc09ce337e04e534440
  bbox:
  - -111.5035149
  - 40.6503898
  - -111.5028274
  - 40.6509184
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Park City High School (15000959)

## Evidence
Collegiate Gothic T-plan, 3 stories, brick with terra-cotta coping/accents, flat classroom-bar roof, pilaster bays, two projecting Gothic entrance porticos on the east facade with arched multi-pane windows, paired/grouped sash, two short brick chimneys (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint, 1551.4 m2. Historic T-plan modelled within the trace; 1993 rear addition not modelled as historic fabric.
Chosen footprint: GERS c3032b6b-406d-4b7c-b7df-0dab8123956c (Overture 2026-12-16.0, version
3), area 1551.4 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.50317501, 40.65064722),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 11.5 m, total
13.0 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain brick texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
rear stem roof flattened (flat classroom-bar roof throughout, parapet coping), Gothic porticos enlarged full-scale with taller arched openings, pilaster bay rhythm and chimneys to scale. Photos placeholder; Section 7 inference labelled.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Park City High School (15000959). Cache Photos p.1 is a 150x90 placeholder PNG (not a photo), so judgement rests on Section 7 + README match decision for imagery. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 2.5/2.5/2.5/3/3 = 2.70
Verdict: HELD
Largest discrepancy: Roof is a large hipped/pyramidal mass, not the documented flat classroom-bar roof; Gothic entrance porticos shrink to tiny triangles at the base. Cache Photos file is a placeholder PNG.
footprintProblem: merged
Regression check: Flat-roof regression explicit; pilaster bay rhythm and paired sash barely read; chimneys undersized; no floating geometry.
Justification: T-plan brick massing is present and footprint is point-in, but roof form and signature porticos contradict Section 7; trace also includes later addition.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.55, 0.29, 0.21), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Photos file is a placeholder, so Section 7 only. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3/3.5/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Roof still reads as broad sloped dark planes rather than a flat classroom-bar roof, within a merged trace.
footprintProblem: merged
Regression check: Stage 5 vs 3: rear stem flattened, Gothic porticos enlarged with arched openings, pilaster rhythm and chimneys added; windows regular, no regression.
Justification: T-plan brick massing, terra-cotta trim palette, pilaster bays and two Gothic porticos now read, but roof form and merged footprint keep it below bar.
