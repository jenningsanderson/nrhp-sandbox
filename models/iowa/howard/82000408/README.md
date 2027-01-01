---
nrhp_ref: '82000408'
name: South Ward School
state: iowa
county: Howard
city: Cresco
address: 500 S. Elm St.
gers_id: 370b73e9-a212-412a-b2f5-da5eacc79007
status: held
held_reason: "DEMOLISHED mid-1980s, removed from NRHP 2019; successor footprint; independent re-judge stage 5 below bar: bell tower added but pyramid cap vs gabled clapboard tower, entrance arch not reading, sash shards"
footprint_problem: demolished
lon: -92.1173038
lat: 43.36723172
eave_height_m: 9.0
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000408.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000408.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000408
  nomination_digitized: text digitized incl. photo; Photos PDF not-digitized (placeholder)
quality:
  verdict: HELD
  mean_score: 2.40
  scores: {massing_roof: 3, openings_bays: 2, features: 3, materials_color: 3, footprint_fit: 1}
  footprint_problem: demolished
  held_reason: "DEMOLISHED mid-1980s, removed from NRHP 2019; successor footprint; independent re-judge stage 5 below bar: bell tower added but pyramid cap vs gabled clapboard tower, entrance arch not reading, sash shards"
  review_status: "independent re-judge stage 5 2026-12-31 (Iowa W2-9, not sculptor); see JUDGE.md"
  evidence_gap: "Photo-reviewed via photo embedded in NPS Text PDF (judge fetched paced); separate Photos PDF is not-digitized placeholder. Demolished — no current building to verify."
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.1173038
  lat: 43.36723172
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000718797f1800757c0dd8b7967feae4540a61023df800757c05dc87e7104af4540b7d100de820757c0aac1ea7e04af4540814875f0820757c096c50e74feae4540718797f1800757c0dd8b7967feae4540
  bbox: [-92.1173669, 43.3671388, -92.1172407, 43.3673247]
publishable: false
---

# 82000408 - South Ward School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script builds stage 5). Rounds in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with evidence.
No generic generator, no photo textures. County index not edited by the
sculptor; coordinator folds status/GERS reassignment in. Status: **held** (independent re-judge stage 5, mean 2.40, HELD; see below).

## Evidence

1896 James Byrne, 2.5-storey brick, raised limestone basement, hipped roof, Romanesque/Late Victorian, stone string courses, brick arcades, sets of five windows (nomination via NPS search index; pdfhost 503). Demolished mid-1980s, delisted 2019, replaced by Elm St Apartments (photo viewed).

## Match decision

Index match 153cfafb (106 m2 house) rejected. Reassigned to 370b73e9 (201 m2, 10x20 m successor apartment on site); documented school modelled on its anchor. footprintProblem: demolished. Anchor is the footprint ring vertex-mean
(-92.1173038, 43.36723172), embedded in
`sculpt.py` as FOOTPRINTS + WKB. Geometry from
`hidden_files/iowa-2026-12-31/overture-iowa-w123.json`.

## Stages

1 massing: basement + 2 floors + hip roof + entrance bay + chimneys. 2 openings: five-window sets both long faces/floors, arched sash, dormers, door. 3 materials: brick/limestone string courses, cornice, steps; wall baseColorFactor written.

## Independent judge (2026-12-31, Iowa W2-9)

Mean 2.40 (massing 3, openings 3, features 2, materials 3, footprint 1), verdict **HELD**, status `held`, footprintProblem `demolished`. Full review in `JUDGE.md`. Photo-reviewed via photo embedded in NPS Text PDF (judge fetched paced); separate Photos PDF is not-digitized placeholder. Demolished — no current building to verify.

## Stage-5 fix (2026-12-31, held pending re-judge)

Entrance pavilion enlarged with wide entrance and enclosed clapboard bell tower above it (regular belfry openings, pyramid cap); hip roof lowered; corbel brackets added; lower/upper sash regularised to rect (cached NPS Text photo evidence via JUDGE). Demolished/footprintProblem unchanged. Candidate = stage 5. Wall `baseColorFactor` written (wall_color_from_stage=3); extras stage 5 / held-pending-re-judge; `rounds/stage-5.gltf` = `candidate.gltf`; `render.png` re-rendered. Prior judge scores/verdict above unchanged until independent re-judge.

## Independent re-judge — stage 5 (2026-12-31, Iowa W2-9)

Mean 2.40 (massing 3, openings 2, features 3, materials 3, footprint 1), verdict **HELD**, status `held`, footprintProblem `demolished`, publishable false. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3 — not met. Full review in `JUDGE.md`. No sculpt edits by judge; county index not edited by judge (coordinator folds status/quality/footprint in).
