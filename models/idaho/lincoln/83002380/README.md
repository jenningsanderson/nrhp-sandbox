---
nrhp_ref: '83002380'
name: Myers School
state: idaho
county: lincoln
city: Shoshone
address: W of Shoshone
gers_id: ab4b5e3b-a97b-4649-83eb-51b4408a4e5f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.48982612500001
lat: 42.957730999999995
eave_height_m: 3.4
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002380
sculpt: sculpt.py
anchor:
  lon: -114.48982612500001
  lat: 42.957730999999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000015361c75a9f5cc04e98309a957a4540affe19ef589f5cc090e91a77947a4540df292ed8579f5cc03bc5aa41987a4540671e0ab0599f5cc0f973c064997a4540015361c75a9f5cc04e98309a957a4540
  bbox:
  - -114.4899157
  - 42.9576558
  - -114.4897366
  - 42.9578062
footprint_problem: wrong-shape
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 2.5
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002380 — Myers School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged HELD), `stage-5.gltf`
(judge fix round, = candidate). No stage-4 (judge gate scores stage 3).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story nearly square school, shingled hipped roof close eaves exposed rafters, exterior red-brick chimney on southeast wall, wide centred facade entrance flanked by symmetrically-placed windows, panel of six window frames offset left on northwest wall, rear smaller doorway offset left, small low ash clean-out only opening on southeast wall, large dressed lava lintels, deteriorating shell. Photo from southwest viewed.

## Match decision

Score 90/dist 0, only candidate, 13.9x9.9 m - longer than 'nearly square' text, wrong-shape; modelled to footprint. No alternative. Chosen GERS `ab4b5e3b-a97b-4649-83eb-51b4408a4e5f` v4, score 90.0, dist 0.0 m, area 138.1 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.489826125, 42.957731000), never the NRHP point (-114.48985188699999, 42.95776596200005).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u at 67.0 degrees, 13.9x9.9 m
   footprint envelope, roof/massing per nomination (see sculpt.py `massing`).
2. Openings/features: plain sash/shop/door/arch openings with documented
   counts, no X/star muntins (see `openings`).
3. Refinement: bands, piers/columns, chimneys, steps, dormers as documented
   (see `refinement`); lettering/signage not modelled.

Eave 3.4 m/total 6.0 m from photo proportion.
Wall [0.24, 0.21, 0.19, 1], roof [0.36, 0.32, 0.27, 1], accent [0.08, 0.11, 0.14, 1], texture stone;
wall baseColorFactor set so colour reads without beige texture.
Gaps: Facade long side chosen from photo; boarded openings shown dark. Mapillary not used.

## Stage 5 fix (after HELD stage-3 judge, mean 2.80, footprintProblem: wrong-shape)

Hip steepened to photo pitch, ridge shortened toward pyramid (total 6.9 m); tall red-brick SE chimney; dressed lava lintels; ash clean-out small/low SE only. Cap: wrong-shape.

Ship everything, quality noted; verdict remains HELD until re-judge.

## Judge reviews

# Judge — 83002380 Myers School (stage-3, independent)

Method: rendered `rounds/stage-3.gltf` in 4 rotations (0/90/180/270, depth-buffered), compared with nomination Section 7 text and Photos sheet in cache-tranche2-14, and README match record. No sculpt.py/README edited.

Assessment: Centred wide entrance flanked by windows, six-window panel on one side, rear offset door, exterior chimney and dark lava walls match counts; plain openings. But massing is stretched (13.9x9.9 m footprint, wrong-shape capped), roof pitch far too shallow, chimney brown not red brick, dressed lava lintels absent, ash clean-out not read, facade on long side contradicts nearly-square form.

Fix instructions: 1. Steepen hip roof to photo pitch, shorten ridge toward pyramid. 2. Red-brick exterior chimney on southeast wall. 3. Add large dressed-stone lintels; small low ash clean-out only on southeast wall. 4. Re-examine footprint vs nearly-square plan; do not pass on stretched envelope.

Scores: 2.5/3.5/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Roof is a low hip over an elongated block vs nearly square school with steep hipped/pyramidal roof in photo.
footprintProblem: wrong-shape

Final scores: 3/3.5/2.5/2.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Stretched elongated plan contradicts the nearly square school, and the steepened roof is saturated brown.
footprintProblem: wrong-shape
