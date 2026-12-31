---
nrhp_ref: 80000420
name: Parsons Homestead
state: new-hampshire
county: rockingham
city: Rye
address: 520 Washington Rd.
gers_id: 9d69f092-b1e0-4468-ab4a-edc50aa66afc
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -70.77046039999999
lat: 43.013469675
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000420.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000420.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000420
sculpt: sculpt.py
anchor:
  lon: -70.77046039999999
  lat: 43.013469675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000e0176244db151c0dd4da6c0b881454013b875374fb151c07cf1457bbc8145406b6dd04d51b151c036ef93feb981454066b6d03a4fb151c02c0bcb44b68145400e0176244db151c0dd4da6c0b8814540
  bbox:
  - -70.7705874
  - 43.0133749
  - -70.7703334
  - 43.0135645
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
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

# 80000420 — Parsons Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: awaiting independent judge; identity assumptive (nearest <=25m). No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

2.5-story frame dwelling, two chimneys, five-bay west front with pedimented central pavilion projecting ~2ft, fanlight doorway flanked by narrow windows, 6/6 sash with blinds, guilloche frieze, fieldstone/granite foundation, rear (southeast, 1860) ell, 19th-c. bay window on south wall. Photo 1 + caption viewed.

## Match decision

Chosen 9d69f092 v4 score21.2 dist18.8m area214.4, 16.4x13.4m rectangle - nearest, assumptive flagged; others >=237m rejected.
Anchor = footprint ring vertex-mean (-70.7704604, 43.0134697), never the NRHP point
(-70.77018525099999, 43.01358705100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination/photos (u at -50.7°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/vents as documented; lettering not modelled.

Eave 6.6m/total 9.6m 2.5 stories from photo; Overture height 5.35m below eave, not used. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (addressing judge largest discrepancy)

Black blinds added flanking every front window and the pavilion upper window; narrow windows flanking the pavilion doorway plus pavilion side windows added; rear ell slimmed/lowered (remaining rectangular footprint, possibly shed, left unmodelled -- ell-vs-shed split still unverified); chimneys enlarged and greyed. Judge 3/3/3/3/3=3.0 HELD, complex footprint.

## Judge reviews

# Judge review — 80000420 Parsons Homestead
Judge agent: 3934c402-ed37-4f85-840b-fc2da1bf8c3e
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Add black blinds and the narrow flanking/side windows of the central pavilion, and verify how much of the rectangular footprint is ell versus shed/barn.
footprintProblem: complex
Five-bay west front, projecting pedimented central pavilion, fanlight, south bay window, rear ell and two chimneys are all present in code/render.
Pavilion narrow windows and the photo's prominent black blinds are missing, flattening the facade rhythm.
Ell massing is bulky relative to the main block and the assumptive rectangular footprint may merge house, ell and shed.
White clapboard/dark roof correct; chimney accent is too black/small in render.

## Re-judge after stage 5
Re-judge scores: 3/4/4/3/3 = 3.4
Verdict: HELD
Largest discrepancy: Ell-versus-shed split of rectangular footprint unverified; identity assumptive
footprintProblem: complex
Improvement vs prior 3.0: black blinds flank front/pavilion windows, narrow pavilion flanking and side windows added, ell slimmed/lowered, chimneys enlarged/greyed.
Five-bay front, pedimented pavilion with fanlight, south bay window and rear ell retained; openings regular, no regression vs stage 3.
Unmodelled footprint remainder and assumptive match keep it held just below bar.
