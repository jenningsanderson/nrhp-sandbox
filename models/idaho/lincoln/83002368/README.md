---
nrhp_ref: '83002368'
name: Gaches, George H., Cellar and Ice House
state: idaho
county: lincoln
city: Shoshone
address: NW of Shoshone
gers_id: a193b3bd-2039-428e-a350-313e413df6df
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.44608716666666
lat: 43.01875638333333
eave_height_m: 2.1
total_height_m: 2.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002368
sculpt: sculpt.py
anchor:
  lon: -114.44608716666666
  lat: 43.01875638333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006ba5c63a8b9c5cc095b6b8c667824540351367a08d9c5cc01e6cb1db67824540b2906fa58d9c5cc09c4b169c66824540edabbc2e8d9c5cc0494dbb9866824540a0c959338d9c5cc00e219d70658245409b406c448b9c5cc06d29d65f658245406ba5c63a8b9c5cc095b6b8c667824540
  bbox:
  - -114.4461454
  - 43.0187187
  - -114.4459979
  - 43.0187945
footprint_problem: one-of-several
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002368 — Gaches, George H., Cellar and Ice House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged HELD), `stage-5.gltf`
(judge fix round, = candidate). No stage-4 (judge gate scores stage 3).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Cellar about 20 ft square, shallow dirt-covered gable roof, low windowless double walls, plank entrance door reached by steps down, heavy beams above entrance. Ice house similar size, in ruins in 1983: three walls and one gable wall remain, taller walls. Photos of cellar (southeast) and ruined ice house (northeast) viewed.

## Match decision

Nearest 16.8 m assumptive, L-shaped 88 m2 apparently spanning cellar+ice-house ruin; modelled cellar at west portion and low ruined walls east, flagged one-of-several/wrong-shape in evidence. Next candidate 26.1 m rejected. Chosen GERS `a193b3bd-2039-428e-a350-313e413df6df` v4, score 23.2, dist 16.8 m, area 87.6 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.446087167, 43.018756383), never the NRHP point (-114.44614254799995, 43.01856939400005).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u at -1.3 degrees, 11.9x8.1 m
   footprint envelope, roof/massing per nomination (see sculpt.py `massing`).
2. Openings/features: plain sash/shop/door/arch openings with documented
   counts, no X/star muntins (see `openings`).
3. Refinement: bands, piers/columns, chimneys, steps, dormers as documented
   (see `refinement`); lettering/signage not modelled.

Cellar eave 2.1 m/total 3.1 m low earth-covered form; ruin walls 1.5 m.
Wall [0.24, 0.21, 0.19, 1], roof [0.38, 0.34, 0.28, 1], accent [0.08, 0.11, 0.14, 1], texture stone;
wall baseColorFactor set so colour reads without beige texture.
Gaps: Exact split between cellar and ruin within footprint unverified. Mapillary not used.

## Stage 5 fix (after HELD stage-3 judge, mean 3.00, footprintProblem: one-of-several)

Cellar ~20 ft square, shallow dirt gable (total lowered, earth tone); recessed door, descending trench treads/cheeks, heavy dark beams; ruin three taller irregular walls + gable triangle, aligned no gap. Split unverified; cap: one-of-several.

Ship everything, quality noted; verdict remains HELD until re-judge.

## Judge reviews

# Judge — 83002368 Gaches, George H., Cellar and Ice House (stage-3, independent)

Method: rendered `rounds/stage-3.gltf` in 4 rotations (0/90/180/270, depth-buffered), compared with nomination Section 7 text and Photos sheet in cache-tranche2-14, and README match record. No sculpt.py/README edited.

Assessment: Windowless low walls, single plank door with lintel/steps, and dark lava colour suit the cellar; both structures attempted in one footprint (one-of-several). But cellar is elongated not ~20 ft square, roof pitch/form wrong, heavy entrance beams read as a cream lintel, steps do not descend, and ice-house ruin lacks taller gable wall/three-wall irregularity. Split within L footprint unverified.

Fix instructions: 1. Make cellar ~6.1 m square with shallow uneven dirt-covered gable (earth tone). 2. Recess door with descending steps and heavy dark beams. 3. Rebuild ruin as three taller irregular walls plus one gable wall, attached/aligned per footprint without the detached gap. 4. Flag split as unverified in README.

Scores: 3/3.5/2.5/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Cellar roof is a steep hip-like mass, not the shallow dirt-covered gable; ruin is a neat detached rectangle with a gap.
footprintProblem: one-of-several

Final scores: 3/3.5/2.5/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Ice-house ruin is a neat block with a white slit and gap, not taller irregular three-plus-gable walls.
footprintProblem: one-of-several
