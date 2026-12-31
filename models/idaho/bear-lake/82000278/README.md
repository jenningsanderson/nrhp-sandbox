---
nrhp_ref: '82000278'
name: Jaussi Bungalow
state: idaho
county: bear-lake
city: Paris
address: 170 E. 2nd, North
gers_id: c8c7502b-c36f-454e-91fa-2f169be63bcc
overture_version: 2
status: finished
held_reason: null
lon: -111.396157
lat: 42.2309055
eave_height_m: 3.3
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000278
sculpt: sculpt.py
anchor:
  lon: -111.396157
  lat: 42.2309055
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009dbe9eaf59d95bc0b8c9a8328c1d45409dbe9eaf59d95bc0b62dca6c901d4540d1cb28965bd95bc0b62dca6c901d4540d1cb28965bd95bc0b8c9a8328c1d45409dbe9eaf59d95bc0b8c9a8328c1d4540
  bbox:
  - -111.396215
  - 42.230841
  - -111.396099
  - 42.23097
footprint_problem: one-of-several
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000278 — Jaussi Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Virtually unaltered frame bungalow front-facing gable inset porch left, shiplap gable with Palladianesque window (large central light, multi-pane transom strip above, two narrow divided lights either side), large figure-four brackets clothes-pin bargeboards, frieze narrow vertical ceiling strips between wider horizontals separating stories, exposed rafters side eaves, single battered post left corner inset porch, downstairs mullioned-upper windows, square window bay west side near front, small flat-roofed frame garage left front unmodelled. Photo from northeast.

## Match decision

Chosen score 36.9 dist 3.1m area 136.3m2 9.6x14.3m = house; garage separate/unmatched: one-of-several, house modelled only. Chosen GERS `c8c7502b-c36f-454e-91fa-2f169be63bcc` v2, score 36.9,
dist 3.1 m, area 136.3 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.3961570, 42.2309055), never the NRHP point
(-111.39606147899997, 42.23091688400007).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 9.6×14.3 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 3.3 m / total 6.7 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.86, 0.82, 0.74, 1],
roof [0.34, 0.3, 0.28, 1], trim (second tone) [0.95, 0.92, 0.86, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture clapboard; wall material white baseColorFactor with tinted
texture. Gaps: Front north, porch inset NW; garage unmodelled. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000278

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: The main roof plane cuts across the Palladian gable window and the inset porch reads as a notch rather than a porch.
footprintProblem: one-of-several

Nomination/photo: frame bungalow, front gable with Palladianesque window, figure-four brackets/clothes-pin bargeboards, inset porch on a battered post, west square bay, separate garage. Model: house footprint, gable window group, bay and shiplap colour are present and garage honestly omitted, but roof/porch geometry is muddled and brackets are token.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): Palladian group resized/repositioned clear of the roof planes (central light, transom strip, narrow side lights inside gable slope); inset porch rebuilt with deck, fascia, tapered battered post and rail; square west bay walled with hip cap; figure-four brackets enlarged. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Inset porch and figure-four brackets remain token beside the photo, and the separate garage is absent.
footprintProblem: one-of-several

Re-judge: Palladian group now sits clear of roof planes, inset porch has deck/battered post/rail and west bay is walled with hip cap; mean remains below pass, garage omission is one-of-several.

Fix round (stage-6, awaiting final re-judge; scores/verdict above unchanged): inset porch given full scale (chunkier battered post with pedestal/capital, beam with knee braces, side rail); figure-four brackets enlarged, clothes-pin bargeboard strips up both front slopes, exposed rafter tails and west-wall sash added; separate garage remains one-of-several outside the house footprint, not modelled. Saved as rounds/stage-6.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

## Final re-judge (stage-6)
Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Palladian gable window and porch door/window group are crude and side/rear sash are invented.
footprintProblem: one-of-several

Stage-6 verified: inset porch is full scale with chunky battered post, beam/knee braces, rail and steps; figure-four bracket blocks, clothes-pin bargeboard strips, side rafter tails and west sash are present. Candidate byte-identical to stage-6; textured renders show beige shiplap/clapboard, front gable, west square bay and Palladian central/transom/side-light group matching the northwest photo in arrangement.

Openings remain 3: mullioned upper sections are not really modelled, porch openings jumble behind the post, and east/rear sash grids are undocumented. Gable is shiplap-coloured rather than dark as photographed and bbox overshoots the 9.6x14.3 m house footprint (11.21x15.51 m, height 7.0 m vs 6.7 m). Separate flat-roofed garage is absent, hence one-of-several, which is not a cap. No regression from stage 5.
