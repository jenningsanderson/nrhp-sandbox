---
nrhp_ref: '82000328'
name: Nampa First Methodist Episcopal Church
state: idaho
county: canyon
city: Nampa
address: 12th Ave., S. and 4th St.
gers_id: 2c843b6d-74ef-4a90-93e0-4b5251ad8851
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: none
identity_confidence: high
lon: -116.562683167
lat: 43.5761085
eave_height_m: 8.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000328
sculpt: sculpt.py
anchor:
  lon: -116.562683167
  lat: 43.5761085
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006a34b91803245dc005a73e90bcc94540ac8bdb6800245dc0e5f1b4fcc0c9454016a6ef3504245dc0890ad5cdc5c945404f3c670b08245dc074b2d47abfc94540522635b401245dc06d3cd862b7c94540ee7a698a00245dc072c5c551b9c945406a34b91803245dc005a73e90bcc94540
  bbox:
  - -116.562991
  - 43.575909
  - -116.562525
  - 43.576349
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000328 — Nampa First Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate), `stage-5.gltf` (judge fix), `stage-6.gltf` (= candidate, judge fix).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent re-judge of stage 6. Judge scores in JUDGE.md are for stage 3.

## Evidence (Section 7 read; Photos viewed)

L-shaped Romanesque Revival ensemble: 1922 stone gymnasium two-story flat roof stepped parapet tall two-story window strips four bays; 1923 Sunday School two-story low hipped roof stone, round/square windows recessed panels, entrance double door stained lunette; 1938 buff-brick sanctuary 45ft9in x 76ft10in hip-and-ridge, two-story parapeted gabled bays both street elevations large louvered oculus, tripartite round-arched entrance narrow elevation gabled porch, triple round-arched stained windows, flanked narrow bays corner pilasters. Photo view from north.

## Match decision

nearest ensemble outline dist7.7m score32.3 area851m2 named Sandstone Event Center, 41.4x28.5m L group; rejected small neighbor rectangles.
Anchor = footprint ring vertex-mean (-116.562683167, 43.576108500), never the NRHP point
(-116.56254573799998, 43.57606853000004). Overture 2026-12-16.0, GERS 2c843b6d-74ef-4a90-93e0-4b5251ad8851 v2,
score 32.3, dist 7.7m, area 851.0m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u -41deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 8.4 m / total 11.6 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall (buff brick) [0.76, 0.60, 0.40, 1], roof/stone [0.44, 0.39, 0.33, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: stone vs buff-brick sections share one wall material; interior stage boundaries approximate. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Two-material split: sanctuary in buff-brick wall material [0.76,0.60,0.40] (brick texture), stone gymnasium/Sunday School in grey-brown roof material [0.44,0.39,0.33]; front and west parapeted gabled bays both modelled with roofs, triple arches and enlarged oculi; section bases split. footprintProblem: none. Verified no-arg `sculpt.py` run (PATH=$HOME/.local/bin:$PATH, uv); `candidate.gltf` copied to `rounds/stage-5.gltf` and byte-identical (cmp), rendered for review. Wall baseColorFactor set explicitly in sculpt.py so the wall colour reads in render (not beige). JUDGE.md unchanged. Status remains held pending independent re-judge.

## Stage-6 fix (2026-12-31)

Two-tone materials restored: buff-brick sanctuary lightened to [0.82,0.68,0.48] with brick texture, stone gymnasium/Sunday School given their own fifth 'stone' material with stone-course texture [0.62,0.56,0.48] (appended primitive in sculpt.py; shared writer knows only wall/roof/trim/accent), roofs back to plain dark grey-brown. Root cause of orange brick/flat stone: wall baseColorFactor equalled the texture colour, squaring/darkening it — now white on both textured materials. Gabled-bay oculi rebuilt as 9-row round discs. footprintProblem: none. Verified no-arg `sculpt.py` run (uv); `candidate.gltf` copied to `rounds/stage-6.gltf` and byte-identical (cmp), rendered at 4 azimuths and regression-checked against stage 5. Plain sash dark glazing [0.10,0.14,0.18] retained. JUDGE.md unchanged. Status remains held pending independent re-judge.

## Judge reviews

Scores: 3.5/3.5/3.0/3.0/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Stone gymnasium/Sunday School and buff-brick sanctuary share one uniform tan material and the sanctuary gabled bays and oculi read weakly
footprintProblem: none

Final scores: 3.5/3.0/3.5/3.0/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Stone gymnasium/Sunday School lost its texture to flat dark grey-brown and sanctuary brick reads orange, not buff
footprintProblem: none

Final scores: 3.5/3.5/3.0/3.0/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Stone-course texture covers the gymnasium flat roof and sanctuary side flanking bays are blank
footprintProblem: none
