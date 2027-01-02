---
nrhp_ref: '10000049'
name: Waddell Block
state: south-dakota
county: Haakon
city: Philip
address: Lot 1, Block 7
gers_id: ea197633-6ba6-47e0-ad53-2bf0e52fe884
status: held
held_reason: "held: orientation/footprint identity inferred, Section 7 vs photo captions conflict (footprint 2.5)"
footprint_problem: wrong-shape
lon: -101.664943
lat: 44.04152995
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000049.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000049.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000049
sculpt: sculpt.py
anchor:
  lon: -101.664943
  lat: 44.04152995
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json candidate 0)
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000b6e8ae36906a59c077b92d36520546401b0de02d906a59c0cb1f1d684f0546406b717ca38c6a59c07e54c37e4f054640054d4bac8c6a59c029eed34c52054640b6e8ae36906a59c077b92d3652054640
  bbox:
  - -101.6650521
  - 44.0414858
  - -101.6648339
  - 44.0415741
quality:
  verdict: HELD
  score: 3.20
  footprint_fit: 2.5
  massing_roof: 3.5
  openings_bays: 3.0
  features: 3.5
  materials: 3.5
  held_reason: "held: orientation/footprint identity inferred, Section 7 vs photo captions conflict (footprint 2.5)"
  review_status: independent re-judge 63b41638-e068-42b4-99e4-042eba3ff1fd 2026-12-31 (stage 5, see JUDGE.md); stage-3 judge d96617d4-34b4-41bb-b7eb-0d843f071b02
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 10000049 - Waddell Block

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate hash-verified equal to `rounds/stage-5.gltf`). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary needed. Status: **held pending re-judge after stage-5 fix** (stage-3 HELD, mean 2.90, independent judge 2026-12-31, see JUDGE.md), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text PDF photos viewed (separate Photos file is a placeholder PNG, not digitized; photos inside Text PDF: long facade + stucco short end with garage door). Section 7: two-story brick, flat roof, recessed entry, glass bays, ten 2nd-floor windows, stone band/hoods, corbelled cornice, name stones. PDFs cache-first in the shared South Dakota NPS cache (`10000049-Text.pdf`, `10000049-Photos.pdf`, extracted text + rendered photo pages viewed 2026-12-31).

## Match decision / footprintProblem evidence

Top candidate ea197633 v4 accepted as location (point-in-footprint, score 90, 17.3x9.5 m) but wrong-shape/orientation: nomination calls the ten-window facade the east elevation, which cannot fit the 9.5 m east side; photo shows long facade + short stucco end, so facade is modelled on the long south side and the conflict flagged for judge/index. No duplicate GERS. Anchor vertex-mean, unverified. footprintProblem (single value): `wrong-shape`.

## Stages

1 massing: two-story brick block, flat roof, facade parapet. 2 identity: recessed entry, storefront bays, ten upper windows, garage door. 3 refinement: stone basement/bands, name stones, corbelled cornice.

## Palette / heights

Fort Pierre brick, stone trim, dark flat roof/sash. Heights photo-estimated: eave 7.6 m, parapet 8.2 m (Overture height 4.4 m rejected for two stories).

## Gaps / unmodelled

Facade orientation conflict (above) is the key judge question; west/south party-wall elevations have no modelled openings.

## Judge (2026-12-31, independent, agent d96617d4-34b4-41bb-b7eb-0d843f071b02)

Scores massing/roof 3.5, openings/bays 3.0, features 2.5, materials 3.0, footprint fit 2.5; mean 2.90; verdict **HELD**. Largest discrepancy: Orientation/elevation assignment: Section 7 puts the ten-window facade on the east and the stucco elevation with small garage door + one second-floor window on the north (short end in the photo), but the model puts the facade on the long south wall and the garage door/window on the long north wall, with brick (not stucco) side walls. Either the footprint long axis or the nomination compass points are wrong; the model currently satisfies neither reading. Recessed central entry is also flush, with three doors merged into one dark opening. Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31)

Stage 5 fix (2026-12-31): orientation evidence resolved as far as possible from the Text-PDF photo captions (WaddellBlock_..._0001 South, _0002 East, _0003 South): the ten-window facade is the long south wall and the stucco elevation is the short east end, contrary to Section 7 compass labels (east facade / north stucco) - model now follows the captions/footprint long axis, conflict documented here rather than in index.yaml. Central entry truly recessed (facade cheeks + upper facade) with three wood doors and sidelights; four storefront bays with transom panels; ten 1/1 windows with stone sills/hoods and stone band at hood line; east end stucco-differentiated with garage door toward north and upper window toward south; basement cut-stone band facade-only; name stones/corbels reduced. Footprint/anchor/GERS unchanged. Rendered SE and compared with Text-PDF south/east photos. Status held pending independent re-judge; no new scores claimed.

## Stage 5 independent re-judge (2026-12-31, agent 63b41638-e068-42b4-99e4-042eba3ff1fd)

Scores massing/roof 3.5, openings/bays 3.0, features 3.5, materials 3.5, footprint fit 2.5; mean 3.20; verdict **HELD**; status held, publishable false. Held reason: held: orientation/footprint identity inferred, Section 7 vs photo captions conflict (footprint 2.5). Largest discrepancy: Orientation follows photo captions/footprint long axis against Section 7 compass labels; that identity/placement inference is unresolved, so footprint fit is not raised on geometry alone. Upper windows are evenly spaced vs photo grouping (4+2+4), storefront panes read as small grids vs single/double panes with large metal transom panels, name stones are blank slabs. Full review, regression/detail pass and fixes in JUDGE.md (stage-5 section). Candidate hash-verified equal to `rounds/stage-5.gltf` (`7247cd58c55287c1f611a98c92066a31374ec460c0ac31e1c61eec07c64a699a`).
