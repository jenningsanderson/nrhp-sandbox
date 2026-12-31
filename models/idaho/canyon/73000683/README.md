---
nrhp_ref: '73000683'
name: Middleton Substation
state: idaho
county: canyon
city: Middleton
address: SR 44
gers_id: 3b415947-85e2-491a-bbb5-b122f41537fc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.6172535
lat: 43.706139
eave_height_m: 3.5
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000683.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000683.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000683
sculpt: sculpt.py
anchor:
  lon: -116.6172535
  lat: 43.706139
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000094a2957b81275dc0cefbff3861da4540f4de180280275dc0397ea83462da4540234910ae80275dc05072874d64da4540c30c8d2782275dc0e5efde5163da454094a2957b81275dc0cefbff3861da4540
  bbox:
  - -116.617319
  - 43.706092
  - -116.617188
  - 43.706186
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000683 — Middleton Substation

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.
Identity confidence: low-medium (size convergence; two close candidates).

## Evidence (Section 7 read; Photos PDF viewed)

One-story wooden substation approx. 16 by 30 feet with two-story tower centrally placed in front housing entrance, wide overhanging eaves on slender stick brackets, Italianate flat-pitch roofs, narrow-board outlining, stucco walls, composition roof, large east transformer room and small west office. Photo shows central tower with double door, bracketed eaves and tall sash.

## Match decision

Rejected nearest larger 13.4x12.3m/160m2 outline (consistent with brick power station next door in text) for 8.0x7.8m/62m2 candidate 11.8m from point, closer to documented 9.1x4.9m plus tower; identity remains unsure-match.
Candidate 3b415947-85e2-491a-bbb5-b122f41537fc v2, score 28.2, dist 11.8m, area 62.2m2, evidence ['dist 11.8m'].
Anchor = footprint ring vertex-mean (-116.6172535, 43.706139), never the NRHP point [-116.61745551199999, 43.70619577200006].

## Model / stages / palette / heights

1. Massing: documented-form block 9.1x4.9m in footprint frame (u at 24.6°), offset (0,0) from anchor; roof form per nomination.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.78, 0.74, 0.66, 1], roof [0.36, 0.34, 0.32, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture stucco; eave 3.5m / total 6.0m from nomination stories/dimensions and photo proportion.

Gaps: Which candidate is the substation cannot be proven from matches; tower roof form from photo. Mapillary not used — NPS text/photos were sufficient.

## Fix round (stage 5)

Judge (stage 3): Scores: 3.5/3.5/3/3.5/2.5 = 3.2; Verdict: HELD; Largest discrepancy: Stick-bracket eaves missing and double door is a black slab; match identity unconfirmed.; footprintProblem: unsure-match

Fix: Stick brackets added/extended on front, back and tower eaves as stepped slender brackets; double door rebuilt as framed wooden leaves with glazing and centre stile (no black slab); corner boards and narrow-board bands added. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: Unsure-match identity remains unproven; no certainty fabricated. Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Judge reviews

Scores: 3.5/3.5/3/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Stick-bracket eaves missing and double door is a black slab; match identity unconfirmed.
footprintProblem: unsure-match

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Match identity unproven; stick brackets now dangle as exaggerated sticks and rear wall is blank.
footprintProblem: unsure-match
