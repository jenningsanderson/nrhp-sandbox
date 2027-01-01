---
nrhp_ref: 84002249
name: Cunningham, John F., House
state: utah
county: summit
city: Park City
address: 606 Park Ave.
gers_id: 38d27467-a677-4023-ad1a-acd616618449
overture_version: 2
status: held
held_reason: held pending review
identity_held: false
lon: -111.49752048
lat: 40.64569925
eave_height_m: 4.4
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002249.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002249.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002249
anchor:
  lon: -111.49752048
  lat: 40.64569925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f63a4e76d8df5bc088653387a4524440754efdcdd5df5bc06a183e22a65244408c310b48d6df5bc04b276d05a85244402c7c22f4d8df5bc040f5b468a6524440f63a4e76d8df5bc088653387a4524440
  bbox:
  - -111.4976168
  - 40.645646
  - -111.4974246
  - 40.6457526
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
# Cunningham, John F., House (84002249)

## Evidence
1.5-story pyramid-house variant 1901, long rectangular form deep on lot, gable roof with clipped gable on facade and window in gable section, half of facade recessed behind porch (door+window recessed, single window other half), broad single-pane windows with leaded/stained transoms, two large rear dormers north+south (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 explicitly rejected: 460.4 m2 point-in trace is a merged block, not this house. Reassigned to candidate 1, named 'John F. Cunningham House', score 46.9, 10.5 m, 100.9 m2, size/name convergence.
Chosen footprint: GERS 38d27467-a677-4023-ad1a-acd616618449 (Overture 2026-12-16.0, version
2), area 100.9 m2, candidate score 46.9, distance 10.5 m.
Anchor is the footprint ring vertex-mean (-111.49752048, 40.64569925),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 0.95 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.4 m, total
8.35 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Recessed half-facade porch now reads recessed (inset wall + cheek return); enlarged two rear dormers full scale, clipped-gable/broad facade windows with transom/header.
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Cunningham, John F., House (84002249)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Recessed half-facade porch and two large rear dormers are weak/small in the model; clipped-gable facade window rhythm does not match photo prominence
footprintProblem: none
Regression check: Long rectangular silhouette full scale; openings regular but dormer/porch features under-scaled; porch open; nothing floating; no flat roof
Justification: Named footprint (100.9 m2) after rejecting 460.4 m2 merged trace is convincing, but feature fidelity keeps mean below bar.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Fine leaded/stained transom detail simplified; rear dormers still modest vs photo
footprintProblem: none
Regression check: Recessed half-facade porch and enlarged dormers vs stage 3; clipped-gable silhouette retained, no regression
Justification: Clipped gable, recessed porch, broad windows and two dormers match Section 7/photo; named-footprint match sound.
