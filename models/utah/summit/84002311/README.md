---
nrhp_ref: 84002311
name: IOOF Relief Home
state: utah
county: summit
city: Park City
address: 232 Woodside Ave.
gers_id: 1fd68992-7f52-49c4-a264-c7494ae249dc
overture_version: 1
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49555442
lat: 40.64074138
eave_height_m: 3.6
total_height_m: 6.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002311
anchor:
  lon: -111.49555442
  lat: 40.64074138
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003eef213cb5df5bc051346a19045244407330f6b9b5df5bc0df162cd5055244409085e810b8df5bc087191a4f04524440fb69edc7b7df5bc0759abb4c03524440dd955d30b8df5bc05efcc8080352444007d0effbb7df5bc04cd98e4e025244403eef213cb5df5bc051346a1904524440
  bbox:
  - -111.495617
  - 40.6406954
  - -111.4954367
  - 40.640803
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
# IOOF Relief Home (84002311)

## Evidence
1-story frame hall-and-parlor variant c.1890, gable end (narrow) to street with two double-hung windows, primary facade on south wall with irregular door/window arrangement and two-story porch (lower story exposed by slope drop, door between irregular windows below), gable roof (Section 7 + photo: steep shingle roof, chimney).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 39.8, 0.2 m, margin only 3.9 over candidate 1; 89.7 m2 fits hall-and-parlor variant.
Chosen footprint: GERS 1fd68992-7f52-49c4-a264-c7494ae249dc (Overture 2026-12-16.0, version
1), area 89.7 m2, candidate score 39.8, distance 0.2 m.
Anchor is the footprint ring vertex-mean (-111.49555442, 40.64074138),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.82 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.0 m, total
7.55 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Reduced over-tall massing to 1-story scale (lower slope storey -1.7 m, eave 3.6 m, ridge 6.3 m); two-story south porch full scale, open both levels, columns seated; lower storey opened with windows/door, slope foundation. Identity held (margin 3.9).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — IOOF Relief Home (84002311)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Identity unproven: margin only 3.9; cache does not prove trace. Model is 10.2 m tall with a blank lower storey (slope-exposed) that overwhelms the 1-story hall-and-parlor reading; two-story porch weak
footprintProblem: unsure-match
Regression check: Gable-end-to-street silhouette full scale but over-tall; south facade irregular rhythm approximated; porch open; lower level grounded below grade (ymin -2.6, slope), not floating; no flat roof
Justification: Type/orientation correct, but height/lower-level treatment and identity-held status hold it.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven (margin 3.9); slope-exposed lower storey still makes model read taller than 1-story type
footprintProblem: unsure-match
Regression check: Height reduced (bbox 9.8 to 8.7 m), two-story south porch opened and lower storey fenestrated vs stage 3; no regression
Justification: Gable-end street facade, south primary facade and two-level porch read; identity-held.
