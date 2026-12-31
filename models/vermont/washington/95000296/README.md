---
nrhp_ref: '95000296'
name: Woodbury Town Hall
state: vermont
county: Washington
city: Woodbury
address: VT 14
gers_id: 3fa68b7a-2148-4fab-a05f-1b904bcdf45c
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Shallow sheet-metal
  roof pitch, rescaled 30x40ft hall with distinct rear ell, paired doors with steps, corner boards, four-bay
  sides, white clapboard and chimney removal fix the stage-3 steep-roof/canopy discrepancy with no regression;
  still held below pass bar because pedimented front/triangular fan render as a jagged dark shape and
  side windows are X-slashes.
lon: -72.41550888333333
lat: 44.44079034999999
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000296.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000296.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000296
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Shallow sheet-metal
    roof pitch, rescaled 30x40ft hall with distinct rear ell, paired doors with steps, corner boards,
    four-bay sides, white clapboard and chimney removal fix the stage-3 steep-roof/canopy discrepancy
    with no regression; still held below pass bar because pedimented front/triangular fan render as a
    jagged dark shape and side windows are X-slashes.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none major; Overture height 2.65m is ML under-read
sculpt: sculpt.py
anchor:
  lon: -72.41550888333333
  lat: 44.44079034999999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000239ae557981a52c05dbf60376c3846405204dd03991a52c09f52ca106c3846403b66eabf981a52c071c0f8b3693846403c725aa6951a52c005662a696a384640a725b1ff951a52c0159799886d384640410fb56d981a52c0d41dd5fa6c384640239ae557981a52c05dbf60376c384640
  bbox:
  - -72.4155893
  - 44.4407258
  - -72.4153839
  - 44.4408427
publishable: false
---

# 95000296 — Woodbury Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.6, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Woodbury Town Hall 1842: vernacular Greek Revival one-story gable-front clapboarded structure c.30ft front x 40ft side, 2x4 bays, sheet-metal shallow roof, pedimented gable front with triangular louvered fan, two paneled entrance doors front east facade (Section 7).
- Wide corner boards, heavy pediment trim, concrete steps at each entrance, later rear kitchen ell / shed-roof projection along rear wall.
- Footprint 15.3x10.6m includes rear ell; main hall modelled full footprint.

## Match decision

confident (named Woodbury Town Hall, 2.8m, score 62.2). Chosen 3fa68b7a-2148-4fab-a05f-1b904bcdf45c score 62.2, dist 2.8m,
area 155.0m2, Overture height 2.652268409729004, name 'Woodbury Town Hall',
evidence ['dist 2.8m', "name-sim 1.00 'Woodbury Town Hall'"]. Anchor = footprint ring vertex-mean
(-72.41550888333333, 44.44079034999999), never the NRHP point [-72.41539889299997, 44.440720457000054].
Footprint problem: none major; Overture height 2.65m is ML under-read.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.6m/ridge 7.6m tall one story from photos/text.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Roof lowered to the documented shallow sheet-metal pitch, main hall rescaled to c.30x40ft with a distinct rear ell instead of filling the footprint; pedimented front rebuilt with heavy trim, triangular louvered fan, paired entrance doors with concrete steps and wide corner boards; side elevations regularised to four bays, walls corrected to white clapboard, undocumented chimney removed. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 112746, sha256 25bbfc6cf4e8da027076e08b345a3ce747b41a2f786294a2d935199186f1364d.
