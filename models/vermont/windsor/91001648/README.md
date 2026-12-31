---
nrhp_ref: '91001648'
name: Gate of the Hills
state: vermont
county: Windsor
city: Bethel
address: Jct. of North and Royalton Hill Rds.
gers_id: c7d15b35-657d-497a-b18a-3a4a5f7871c4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Steep front roof,
  three large gabled dormers with quadruple central sash, recessed porch apron/posts/rail, west balcony
  and stone foundation now read, no regression; still held: wood shingles are flat taupe, sash rust-brown,
  dormer/chimney caps read as roof boxes.'
lon: -72.6302614
lat: 43.820926725
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001648.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001648.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001648
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Steep front roof,
    three large gabled dormers with quadruple central sash, recessed porch apron/posts/rail, west balcony
    and stone foundation now read, no regression; still held: wood shingles are flat taupe, sash rust-brown,
    dormer/chimney caps read as roof boxes.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 3
footprint_problem: footprint T-plan main+wing; porch/dormers modelled, flagged
sculpt: sculpt.py
anchor:
  lon: -72.6302614
  lat: 43.820926725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000320b4856592852c019b61c9e14e94540d9243fe2572852c06f22444310e94540f2a08fe8542852c0df196d5512e94540a55f6c6b552852c061962cdd13e9454099582ab9542852c06d58535914e94540e0bfd42a552852c0782ee7ad15e94540a4e9a2d7552852c0c06a1b3515e9454003aa2457562852c0ddaba0b316e94540320b4856592852c019b61c9e14e94540
  bbox:
  - -72.6304527
  - 43.8208088
  - -72.6301711
  - 43.8210053
publishable: false
---

# 91001648 — Gate of the Hills

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.7/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- Gate of the Hills: eaves-front 2.5-story 3x3-bay main block + 1.5-story 3x2-bay east wing, wood-shingled, asphalt gable roofs, stone foundation (Section 7).
- Full-length recessed front porch square posts shingled apron, three gabled dormers front slope (central larger quadruple sash), second-story west balcony.
- Two rectangular brick chimneys north slope quarter points; shed/garage rear separate. Photos viewed.

## Match decision

confident (named, point-in-footprint, score 115). Chosen c7d15b35-657d-497a-b18a-3a4a5f7871c4 score 115.0, dist 0.0m,
area 285.4m2, Overture height 12.8, name 'Gate of the Hills',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Gate of the Hills'"]. Anchor = footprint ring vertex-mean
(-72.6302614, 43.820926725), never the NRHP point [-72.63018207699997, 43.82093431100003].
Footprint problem: footprint T-plan main+wing; porch/dormers modelled, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 10.2m; Overture height 12.8m over-read.
4. Judge gate (stage 3, HELD mean 2.7/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Steep front roof built over the shallow high-eaved roof, three large gabled dormers (central dormer with quadruple sash) replacing the small roof boxes, recessed full-length porch given its shingled apron, square posts and rail, second-story west balcony built, stone foundation band; chimneys retained on the north slope quarter points with bases into the steepened roof.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
