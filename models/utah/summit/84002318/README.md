---
nrhp_ref: 84002318
name: Johnson, Carl G., House
state: utah
county: summit
city: Park City
address: 147 Grant Ave.
gers_id: d2bce023-6bcf-4e08-ac6e-421cf0018c0c
overture_version: 2
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.4936445
lat: 40.64109885
eave_height_m: 3.8
total_height_m: 6.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002318
anchor:
  lon: -111.4936445
  lat: 40.64109885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000077e3930497df5bc00502f8020e5244403034322397df5bc00f2e782c115244405fc99fb998df5bc0ce3eea0a11524440a678019b98df5bc0c3126ae10d52444077e3930497df5bc00502f8020e524440
  bbox:
  - -111.4936966
  - 40.6410486
  - -111.4935924
  - 40.6411491
publishable: false
footprint_problem: unsure-match
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: identity assumptive/provisional — see README match decision
  sculptor_agent: a0615442-0b4f-49cc-9e2f-183399232360
  judge_agent: d2d0839a-4f2b-4b65-8110-885de3de2824
  fix_agent: 647aa8e9-ecf1-47be-89c3-749f39b7eb6a
  rejudge_agent: f235e53b-e832-4e20-97fe-14777d31ccf9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Johnson, Carl G., House (84002318)

## Evidence
1-story frame hall-and-parlor house c.1885, gable roof, rear shed extension, symmetrical facade door slightly off-centre between two 2-over-2 windows, distinctive arch-topped-panel door, porch spanning facade with unique piers and balustrade across porch roof top, drop siding (Section 7 + photo: flat porch roof with rooftop railing).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 33.1 (<34), 6.9 m, margin only 1.5; 87.6 m2 fits hall-and-parlor + rear shed by size/nearest convergence.
Chosen footprint: GERS d2bce023-6bcf-4e08-ac6e-421cf0018c0c (Overture 2026-12-16.0, version
2), area 87.6 m2, candidate score 33.1, distance 6.9 m.
Anchor is the footprint ring vertex-mean (-111.49364450, 40.64109885),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.00 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.8 m, total
6.95 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Flat porch roof thin slab + parapet, rooftop balustrade full scale; arch-topped door; headers, corner boards, denser rhythm. Identity held (33.1).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Johnson, Carl G., House (84002318)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Identity unproven: score 33.1 (<34), margin 1.5; cache does not prove this trace despite distinctive rooftop balustrade being modelled
footprintProblem: unsure-match
Regression check: Hall-and-parlor silhouette full scale; door-between-windows rhythm regular; porch open and its flat roof is flat with rooftop railing as documented; nothing floating
Justification: Strong model (flat porch roof + railing, rear shed), but identity-held stays HELD explicitly; cache does not prove match.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Identity unproven (score 33.1, margin 1.5); cache does not prove trace despite distinctive rooftop balustrade modelled
footprintProblem: unsure-match
Regression check: Flat porch slab/parapet, rooftop balustrade and arch door strengthened vs stage 3; rhythm regular, no regression
Justification: Hall-and-parlor form with signature rooftop railing reads; held on identity/footprint despite mean at bar.
