---
nrhp_ref: '82000263'
name: Beck Barns and Automobile Storage
state: idaho
county: bear-lake
city: Paris
address: Center St.
gers_id: e4399f3d-321f-45fc-b974-392d4c4a4f6d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.4019785
lat: 42.226531
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000263
sculpt: sculpt.py
anchor:
  lon: -111.4019785
  lat: 42.226531
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b98b3045b9d95bc085949f54fb1c4540b98b3045b9d95bc034f3e49a021d4540410ddfc2bad95bc034f3e49a021d4540410ddfc2bad95bc085949f54fb1c4540b98b3045b9d95bc085949f54fb1c4540
  bbox:
  - -111.402024
  - 42.22642
  - -111.401933
  - 42.226642
footprint_problem: one-of-several
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000263 — Beck Barns and Automobile Storage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1880-1930 Beck group along alley west of Main, elongated N-S: north automobile-storage complex (boxy gable-front frame facing east, gabled wing south wall, both painted red; attached unpainted gable-front board-and-batten section; shiplap false front, centered double doors, two 6-light loft windows above, two 12-light north windows in corrugated-metal wall, 6/6 rear loft sash), separate 1-story gabled clapboard garage (large double doors east gable, door+window south), two Paris-type barns south connected by gabled board-and-batten walkway (north barn square-notched hewn log, shingled gable; south barn board-and-batten full-length shingles; hay loft openings, pulley+pointed hay hood south barn; ~45deg roofs), corral/loading chute east. Photos from southeast and northeast.

## Match decision

Chosen top candidate score 30.2 dist 9.8m area 184.1m2 7.5x24.5m N-S strip on alley = storage+garage row; barns are west candidate 246m2, not in chosen footprint. Group modelled individually within strip, barns flagged unmodelled: one-of-several. Chosen GERS `e4399f3d-321f-45fc-b974-392d4c4a4f6d` v1, score 30.2,
dist 9.8 m, area 184.1 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4019785, 42.2265310), never the NRHP point
(-111.40209190199994, 42.226347728000064).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 7.5×24.5 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 4.2 m / total 7.0 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.55, 0.24, 0.18, 1],
roof [0.42, 0.38, 0.34, 1], trim (second tone) [0.62, 0.52, 0.4, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture clapboard; wall material white baseColorFactor with tinted
texture. Gaps: Storage/wing/garage split along strip from text; log/board barns west unmodelled. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000263

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: The two Paris-type barns that headline the listing are absent and the shiplap false front is missing from the storage block.
footprintProblem: one-of-several

Nomination/photos: elongated group with red automobile-storage complex and false front, separate garage, and two connected Paris-type barns with hay openings/pulley, plus corral. Model: red storage and garage blocks with double doors/loft windows in the alley strip are plausible, but barns/corral are unmodelled and one section is a blank tan block.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): both Paris-type barns added (log north, board-and-batten south, hay openings, pulley/pointed hay hood, connecting walkway, corral fence) within the strip; shiplap false front rebuilt full-height with cornice and loft windows. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Barns/storage/garage are compressed into one uniform red row in the alley strip rather than the documented separate group.
footprintProblem: one-of-several

Re-judge: both Paris-type barns with hay openings/pulley/hood, walkway, corral fence and full-height false front are now present, but uniform red materials and compressed layout limit massing/materials.

Fix round (stage-6, awaiting final re-judge; scores/verdict above unchanged): uniform red row broken up: only automobile storage stays red, garage and hewn-log north barn weathered board/log with log courses, south barn full-length shingle tone with shingle courses, corrugated-metal north wall and board-and-batten strips; garage inset and barns staggered/narrowed walkway so the separate group reads with gaps. Saved as rounds/stage-6.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

## Final re-judge (stage-6)
Final scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Whole group is compressed into the alley strip with barn ridges east-west instead of documented south/north hay gables.
footprintProblem: one-of-several

Stage-6 verified: only automobile storage is red (red shiplap texture under white factor); garage, log north barn with log courses, shingle south barn, corrugated-metal north wall and board-and-batten walkway are differentiated, staggered and separated by gaps. Candidate byte-identical to stage-6; storage false front, centred double doors, two loft windows and two north windows match Section 7.

Massing/openings stay 3: barns, garage and walkway are compressed in the 7.5x24.5 m strip (bbox 8.65x24.80 m), barn hay openings/doors face east rather than the documented gables with pulley/pointed hood to the south, garage gable reads red, and corral fence is token posts. Chosen footprint is only part of the four-building group, hence one-of-several, not a cap. Differentiation is a clear improvement with no material regression.
