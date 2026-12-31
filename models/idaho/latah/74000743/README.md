---
nrhp_ref: '74000743'
name: McConnell, W. J., House
state: idaho
county: latah
city: Moscow
address: 110 S. Adams St.
gers_id: 5c4aa8c5-076a-425f-93e2-80b3eb1aa444
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.996797
lat: 46.733256
eave_height_m: 6.5
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000743.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000743.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000743
sculpt: sculpt.py
anchor:
  lon: -116.996797
  lat: 46.733256
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000038691a14cd3f5dc0e52b8194d85d4740b6f292ffc93f5dc014b01d8cd85d4740e6762ff7c93f5dc0a06cca15de5d474067edb60bcd3f5dc071e82d1ede5d474038691a14cd3f5dc0e52b8194d85d4740
  bbox:
  - -116.996892
  - 46.733171
  - -116.996702
  - 46.733341
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000743 — McConnell, W. J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1886 Eastlake two-story clapboard, tall narrow series of two-story bays topped with sharp gables, tall windows/doors, profuse band-sawn decoration in gables/front porch/window surrounds, elaborate curled brackets supporting wide eaves, entry roofs and bay midpoint ledges, corner lot, front porch with arched openings (photo looking NE). Now historical museum.

## Match decision

Nearest candidate 268m2 rectangle N of point; rejected 1912 Center (926m2, named former high school S) and 156m2 house E as neighbours. Chosen 5c4aa8c5-076a-425f-93e2-80b3eb1aa444 v2, score 22.9, dist 17.1 m,
area 268.0 m2. Anchor = footprint ring vertex-mean (-116.996797, 46.733256),
never the NRHP point (-116.99681015899995, 46.73301655300003).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 6.5 m / total 10.3 m from nomination form, documented
dimensions and photo proportion. Wall [0.9, 0.88, 0.82, 1], roof [0.3, 0.28, 0.27, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

Stage-5 fix (judge 2.60, largest discrepancy: two-story bays with sharp gables and arched wraparound porch replaced by plain box, Eastlake decoration absent, 268m2 outline unverified): identity NOT verified against README evidence (nearest candidate, score 22.9, dist 17.1m, neighbours rejected but no name/address convergence) - footprintProblem: unsure-match stands, footprint kept unchanged and form fixed per nomination only, nothing fabricated to confirm identity. Three two-story bays (two west, one south) proud of inset main block, sharp gables to 9.9m, tall sash both floors, midpoint ledges, eave brackets, gable trim; wraparound SW porch with columns, hipped roofs, arched-frieze drops; total 10.3m (chimney). Seated proud plain-sash openings; wall baseColorFactor over light clapboard texture. Candidate = `rounds/stage-5.gltf`; held pending re-judge.

## Judge reviews

Scores: 2/3/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: Series of two-story bays with sharp gables and arched wraparound porch replaced by plain long box with small flat porch; Eastlake decoration absent, 268m2 nearest outline unverified
footprintProblem: unsure-match

## Independent re-judge (stage-5 candidate)

Three sharp-gabled two-story bays and wraparound porch now read, fixing the plain-box massing, but global tint/materials regressed and the unsure-match cap stands regardless of form.

Final scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Footprint identity remains unverified (nearest 268m2 outline, 17.1m, no name/address convergence) and walls render taupe-grey instead of white clapboard with Eastlake decoration still absent
footprintProblem: unsure-match
