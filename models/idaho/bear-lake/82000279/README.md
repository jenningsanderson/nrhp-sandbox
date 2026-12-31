---
nrhp_ref: '82000279'
name: LDS Seminary
state: idaho
county: bear-lake
city: Paris
address: Tabernacle Block
gers_id: 8c71e628-1f76-4115-ba7b-cc0ee89166bc
overture_version: 1
status: finished
held_reason: null
lon: -111.399836
lat: 42.2260245
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000279
sculpt: sculpt.py
anchor:
  lon: -111.399836
  lat: 42.2260245
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001f1494a295d95bc0abe97aa2eb1c45401f1494a295d95bc097ae601bf11c45409acde33098d95bc097ae601bf11c45409acde33098d95bc0abe97aa2eb1c45401f1494a295d95bc0abe97aa2eb1c4540
  bbox:
  - -111.399914
  - 42.225941
  - -111.399758
  - 42.226108
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000279 — LDS Seminary

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

LDS Seminary cross-planned hip-and-ridge orange-red grooved brick: lateral block plain forward surfaces either side outset gabled entry ell (corresponding rear ell) stylized sidelighted/transomed entry 4/4 sash either side, entry ell corner pilasters stylized eave returns, ends of lateral block between corner pilasters six tall 9/9 sashes separated strip pilasters on concrete bases, five such windows outset rear ell, one plain brick chimney cast cap approx. centered rear of ridge. Photo from southeast.

## Match decision

Chosen score 32.4 dist 7.6m area 237.4m2 12.9x18.5m cross-plan envelope; rejected Paris Tabernacle 726m2 named candidate south. Chosen GERS `8c71e628-1f76-4115-ba7b-cc0ee89166bc` v1, score 32.4,
dist 7.6 m, area 237.4 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.3998360, 42.2260245), never the NRHP point
(-111.39966611299997, 42.22599597400006).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 12.9×18.5 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 4.6 m / total 7.6 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.62, 0.32, 0.22, 1],
roof [0.36, 0.34, 0.32, 1], trim (second tone) [0.84, 0.78, 0.68, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture brick; wall material white baseColorFactor with tinted
texture. Gaps: Entry east, lateral block N-S; end-window counts split per end from text. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000279

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Tall 9/9 end windows are rendered as plain dark sash and the entry ell gable is partially swallowed by the main hip roof.
footprintProblem: none

Nomination/photo: cross-planned hip-and-ridge orange-red brick seminary, outset gabled entry ell with sidelighted/transomed entry, six tall 9/9 sashes between pilasters at the lateral ends, five at the rear ell, central chimney. Model: cross plan, entry/rear ells, tall-window rhythm, pilasters, chimney and brick palette match the envelope; glazing bars and eave returns are simplified.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.
