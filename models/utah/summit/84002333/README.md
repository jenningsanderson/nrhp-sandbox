---
nrhp_ref: 84002333
name: Meadowcroft, Charles, House
state: utah
county: summit
city: Park City
address: 951 Woodside Ave.
gers_id: 6d6c37a3-64e5-4971-a44e-4c055256c113
overture_version: 2
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.5008794
lat: 40.64838863
eave_height_m: 3.8
total_height_m: 7.1499999999999995
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002333
anchor:
  lon: -111.5008794
  lat: 40.64838863
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000081655bbc0ee05bc079fa5289fc5244409af5189b0ce05bc0bfa0e0bdfe52444052431b800de05bc0a6e210bb00534440e053ef5f0fe05bc0e31a9fc9fe5244404605f3fc0ee05bc09008d7edfd5244409f64613e0fe05bc00d2abbaafd52444081655bbc0ee05bc079fa5289fc524440
  bbox:
  - -111.5009384
  - 40.6483318
  - -111.5007694
  - 40.6484598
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
# Meadowcroft, Charles, House (84002333)

## Evidence
1-story frame T/L cottage c.1889, gable roofs, stem-wing roof sloping to rear (saltbox-like), porch spanning east side of stem-wing wrapping north side, simple square piers with jigsaw brackets, two windows in cross-wing gable end (+ later square window above), two doors off porch (north cross-wing, east stem-wing flanked by window, original screen door), 2-over-2 windows, shed extension rear of stem-wing (Section 7 + photo: weathered siding).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 38.1, 1.9 m, margin only 1.4 over candidate 1; 102.3 m2 fits T/L + rear shed by size/nearest convergence.
Chosen footprint: GERS 6d6c37a3-64e5-4971-a44e-4c055256c113 (Overture 2026-12-16.0, version
2), area 102.3 m2, candidate score 38.1, distance 1.9 m.
Anchor is the footprint ring vertex-mean (-111.50087940, 40.64838863),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.90 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.8 m, total
7.1499999999999995 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Weathered-siding palette lightened; later square gable window enlarged; jigsaw brackets, wrap-porch balustrade, headers, corner boards. Identity held (margin 1.4).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Meadowcroft, Charles, House (84002333)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unproven: margin only 1.4; cache does not prove trace. Dark brown palette overstates weathered siding; later square gable window/brackets minimal
footprintProblem: unsure-match
Regression check: T/L saltbox-stem silhouette full scale; cross-wing pair + two porch doors rhythm regular; porch open wrapping east+north; nothing floating; no flat roof
Justification: Good type/porch model, but identity-held stays HELD explicitly.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven (margin 1.4); cache does not prove trace
footprintProblem: unsure-match
Regression check: Palette lightened, square gable window/brackets/wrap rail added vs stage 3; rhythm regular, no regression
Justification: T/L saltbox-stem form, wrap porch and cross-wing windows read; identity-held.
