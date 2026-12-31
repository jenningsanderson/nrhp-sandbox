---
nrhp_ref: 75001811
name: Bowman-Chamberlain House
state: utah
county: kane
city: Kanab
address: 14 E. 100 South
gers_id: 5413c446-f439-4701-85be-7b66dc5ad41c
overture_version: 4
status: held
lon: -112.52767775000001
lat: 37.0461544
eave_height_m: 5.4
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001811.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001811.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001811
anchor:
  lon: -112.52767775000001
  lat: 37.0461544
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000078184971c4215cc0d1ebaa9be6854240dd3c7a68c4215cc0e7ab3f1dea8542405f718280c6215cc035a5ab2aea854240fa4c5189c6215cc01fe516a9e685424078184971c4215cc0d1ebaa9be6854240
  bbox:
  - -112.5277427
  - 37.0461001
  - -112.5276128
  - 37.0462087
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
---

# 75001811 — Bowman-Chamberlain House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Bowman-Chamberlain House 1892-94, 14 E 100 South, Kanab: Queen Anne, orange-red brick, rusticated sandstone foundation with dressed belt course, hip+gable wood-shingle roof, front (northwest) porch with spindlework/lathe posts/ball newels/pedimented fan entrance, similar northeast porch, square spire tower with steep hip roof and ornate metal finial, square window bays with stone lintels/sills, double-hung + fixed colored-glass transoms, tower paired windows, gable quarter-round windows flanking chimneys. Text Section 7 + Photo p.1 (front looking west to east) viewed.

## Match decision

Nearest candidate 5413c446 (14.1 m, score 25.9, 134 m2, 11.5x12.0 m) SW of NRHP point, size/orientation converge with tower house; next candidate 41.7 m. Nearest <=25 m rule.
Anchor = footprint ring vertex-mean (-112.52767775000001, 37.0461544),
never the NRHP point [-112.52757098199999, 37.04632755200004]. Footprint 134.3 m2, dist 14.1 m,
score 25.9, sources ['OpenStreetMap'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 5.4 m, total 11.5 m. Eave 5.4, tower spire total 11.5 m from photo proportion (2 story + square tower); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Both porches given decks/entablatures/spindle rails/ball-newel cones and pedimented fan entrance, square window bays with stone lintels/sills on three faces, paired tower windows, coloured-glass transom strips, quarter-round gable discs, regular upper sash; stone foundation/belt/chimneys in trim, dark glass, finial seated on spire; panelised walls.

## Judge reviews

# Judge review — 75001811 Bowman-Chamberlain House (kane County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Queen Anne identity is mostly tower+roof: northwest/northeast porches, spindlework/lathe posts, square window bays, paired tower windows and quarter-round gable windows are absent or token, with openings only near the ground.
footprintProblem: none

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Add both porches with spindlework, lathe posts, ball newels and pedimented fan entrance.
2. Add square bays with stone lintels/sills, double-hung + coloured-glass transoms on both floors, paired tower windows.
3. Steepen/detail square spire tower and ornate metal finial; rusticated sandstone foundation with belt course.

## Re-judge — stage 5 (independent, 2026-12-30)

Independent re-judge (did not sculpt/fix/judge this model originally).
Rendered `candidate.gltf` (= `rounds/stage-5.gltf`, verified identical)
and `rounds/stage-3.gltf` with `pipeline/render_gltf_png.py`; compared
against cache-ut2 nomination Photos/Section 7 evidence, README
(incl. Stage 5 notes) and prior JUDGE.md above. Wall texture/colour
judged from embedded texture + sculpt palette (PNG renderer does not
draw wall texture and triangulates panels); massing/openings/features
from render. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3.

Re-judge scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Queen Anne identity still tower+roof: tower set back behind oversized main hip, NW/NE porches and spindlework token vs front photo.
footprintProblem: none
Regression check: No regression vs stage-3: square bays/paired tower windows/transoms added and finial seated; porch detail still under-scaled.
