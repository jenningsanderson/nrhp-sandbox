---
nrhp_ref: 84002308
name: House at 622 Rossie Hill Drive
state: utah
county: summit
city: Park City
address: 622 Rossie Hill Dr.
gers_id: 4891fb85-7bf5-4ab4-8e7e-ee16a138d6b7
overture_version: 1
status: held
held_reason: held pending review
identity_held: false
lon: -111.48906558
lat: 40.64462562
eave_height_m: 3.8
total_height_m: 7.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002308
anchor:
  lon: -111.48906558
  lat: 40.64462562
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f709fbd14bdf5bc01cf631d5825244400f1eb7a94bdf5bc0fef0f3df83524440ae0caa0d4edf5bc015472fb484524440433fae684edf5bc0e7b45d57825244407fbc57ad4cdf5bc082c1dabd815244409dd5027b4cdf5bc03a99130f83524440f709fbd14bdf5bc01cf631d582524440
  bbox:
  - -111.4891607
  - 40.6445844
  - -111.4889931
  - 40.6446748
publishable: false
footprint_problem: none
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: a0615442-0b4f-49cc-9e2f-183399232360
  judge_agent: d2d0839a-4f2b-4b65-8110-885de3de2824
  fix_agent: 647aa8e9-ecf1-47be-89c3-749f39b7eb6a
  rejudge_agent: f235e53b-e832-4e20-97fe-14777d31ccf9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# House at 622 Rossie Hill Drive (84002308)

## Evidence
1-story frame T/L cottage c.1905, gable roofs, shed additions south+east, simple porch spanning stem-wing wrapping northwest corner, paired 2-over-2 windows in cross-wing gable end, door off porch into west wall of cross-wing, door+1-over-1 window into stem-wing, two further doors (west stem-wing, east shed flanked by window) (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 36.2, 3.8 m, margin 8.5, 87.4 m2 fits T/L + south/east sheds. (Candidate 1, 67.6 m2, is Murdock 84002340's chosen footprint; not claimed here.)
Chosen footprint: GERS 4891fb85-7bf5-4ab4-8e7e-ee16a138d6b7 (Overture 2026-12-16.0, version
1), area 87.4 m2, candidate score 36.2, distance 3.8 m.
Anchor is the footprint ring vertex-mean (-111.48906558, 40.64462562),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 1.04 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.8 m, total
7.05 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
East shed as clean volume with door/windows; conjectural grey roof replaced warm dark shingle; paired-window headers, wrap-porch balustrade, corner boards.
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — House at 622 Rossie Hill Drive (84002308)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3/3.5 = 3.40
Verdict: HELD
Largest discrepancy: South/east shed additions and wrap porch roofs fragment into shards; grey roof palette conjectural
footprintProblem: none
Regression check: T/L silhouette full scale; paired cross-wing windows rhythm regular; porch open wrapping stem/NW corner; nothing floating; no flat roof
Justification: 87.4 m2 trace fits T/L + sheds; solid model just below pass mean on materials/features.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: South/east shed junctions still simplified; fine porch detail omitted
footprintProblem: none
Regression check: East shed clean volume, warm dark roof replaces conjectural grey, wrap-porch rail added vs stage 3; no regression
Justification: T/L form, wrap porch, paired cross-wing windows and shed doors match evidence; footprint fit sound.
