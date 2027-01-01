---
nrhp_ref: '86001437'
name: Polygonal Barn, New Oregon Township
state: iowa
county: Howard
city: Cresco
address: Off IA 39
gers_id: 306d6b1a-e951-4b11-a00a-97b1d0d21484
status: held
held_reason: "Independent re-judge stage 5 below bar: roof flattened but still reads conical not low 16-section gambrel, door shards, silo cap ring, wall colour unverified; ML outline rectangle vs documented 16-gon 70 ft dia."
footprint_problem: wrong-shape
lon: -92.12751325
lat: 43.22566825
eave_height_m: 6.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001437.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001437.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001437
  nomination_digitized: digitized (judge fetched paced 2026-12-31)
quality:
  verdict: HELD
  mean_score: 2.40
  scores: {massing_roof: 3, openings_bays: 2, features: 3, materials_color: 2, footprint_fit: 2}
  footprint_problem: wrong-shape
  held_reason: "Independent re-judge stage 5 below bar: roof flattened but still reads conical not low 16-section gambrel, door shards, silo cap ring, wall colour unverified; ML outline rectangle vs documented 16-gon 70 ft dia."
  review_status: "independent re-judge stage 5 2026-12-31 (Iowa W2-9, not sculptor); see JUDGE.md"
  evidence_gap: "Photo-reviewed: NPS Text+Photos digitized/viewed (one distant elevation); wall colour not verifiable from B/W photo — red remains an assumption, labelled."
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.12751325
  lat: 43.22566825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000008c2d0439280857c00bd5cdc5df9c454057ec2fbb270857c085268925e59c4540c13a8e1f2a0857c0eaebf99ae59c4540de3994a12a0857c04016a243e09c45408c2d0439280857c00bd5cdc5df9c4540
  bbox: [-92.127602, 43.225579, -92.127425, 43.225757]
publishable: false
---

# 86001437 - Polygonal Barn, New Oregon Township

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script builds stage 5). Rounds in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with evidence.
No generic generator, no photo textures. County index not edited by the
sculptor; coordinator folds status/GERS reassignment in. Status: **held** (independent re-judge stage 5, mean 2.40, HELD; see below).

## Evidence

1920, 16-sided, 70 ft diameter, two-pitch 16-section gambrel roof, 13 ft central cement silo, stone foundation, metal roof, small dormers N/S near roof top (nomination/inventory via NPS search index; pdfhost 503). No photo viewed; weathered-red wall assumed.

## Match decision

Index match 306d6b1a kept (3.7 m) but outline wrong-shape/too-small vs documented 16-gon; documented form centred on anchor. footprintProblem: wrong-shape. Anchor is the footprint ring vertex-mean
(-92.12751325, 43.22566825), embedded in
`sculpt.py` as FOOTPRINTS + WKB. Geometry from
`hidden_files/iowa-2026-12-31/overture-iowa-w123.json`.

## Stages

1 massing: 16-gon prism, stone foundation, two-pitch cone roof, silo. 2 openings: south double doors, radial windows, N/S dormers. 3 materials: wood wall/metal roof, eave band, door frame; wall baseColorFactor written.

## Independent judge (2026-12-31, Iowa W2-9)

Mean 2.40 (massing 3, openings 2, features 3, materials 2, footprint 2), verdict **HELD**, status `held`, footprintProblem `wrong-shape`. Full review in `JUDGE.md`. Photo-reviewed: NPS Text+Photos digitized/viewed (one distant elevation); wall colour not verifiable from B/W photo — red remains an assumption, labelled.

## Stage-5 fix (2026-12-31, held pending re-judge)

Gambrel flattened to cached-photo proportions (total 13.6→11.0 m), silo cap shrunk to 13 ft silo, dormers lowered, regular windows on 8 compass facets. Wall colour still unverified from B/W photo. Candidate = stage 5. Wall `baseColorFactor` written (wall_color_from_stage=3); extras stage 5 / held-pending-re-judge; `rounds/stage-5.gltf` = `candidate.gltf`; `render.png` re-rendered. Prior judge scores/verdict above unchanged until independent re-judge.

## Independent re-judge — stage 5 (2026-12-31, Iowa W2-9)

Mean 2.40 (massing 3, openings 2, features 3, materials 2, footprint 2), verdict **HELD**, status `held`, footprintProblem `wrong-shape`, publishable false. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3 — not met. Full review in `JUDGE.md`. No sculpt edits by judge; county index not edited by judge (coordinator folds status/quality/footprint in).
