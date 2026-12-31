---
nrhp_ref: '82000237'
name: Rosedale Odd Fellows Temple
state: idaho
county: ada
city: Boise
address: 1755 Broadway
gers_id: 469c4b8d-8e6c-4544-bee6-6752ce91a217
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.1939868117647
lat: 43.591517970588235
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000237.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000237.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000237
sculpt: sculpt.py
anchor:
  lon: -116.1939868117647
  lat: 43.591517970588235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000120000007cf2b0506b0c5dc0b03d0edeb2cb4540e36da5d7660c5dc0b03d0edeb2cb4540bad7eec3660c5dc0c5c32055b9cb4540e880c932690c5dc06cc0d65bb9cb454059390f82690c5dc02aff5a5eb9cb4540d09a1f7f690c5dc0faa29817bbcb4540299831056b0c5dc0faa29817bbcb4540299831056b0c5dc077f8c66bb9cb4540469737876b0c5dc077f8c66bb9cb4540469737876b0c5dc0c6fda25fb6cb4540db148f8b6a0c5dc0c6fda25fb6cb4540db148f8b6a0c5dc0df5916a7b5cb4540342c465d6b0c5dc0df5916a7b5cb4540342c465d6b0c5dc0b5c6fbccb4cb454005c24eb16a0c5dc0b5c6fbccb4cb4540ed7f80b56a0c5dc0ce226f14b4cb45407cf2b0506b0c5dc0ce226f14b4cb45407cf2b0506b0c5dc0b03d0edeb2cb4540
  bbox:
  - -116.194063
  - 43.5913961
  - -116.1937723
  - 43.5916471
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000237 — Rosedale Odd Fellows Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"parapeted stepped gable, laid up in the rock-faced cast stone used to veneer the entire upper front elevation" "basically boxy, two-story" building; "original plans show a thirty-eight-by-sixty-foot building" row of windows either side of centered IOOF panel, infilled storefront. Photo view from east-southeast.

## Match decision

Point-in 469c4b8d v2 score90 dist0 area524m2, but outline is 22m wide vs documented 38ft (11.6m) front, merging adjacent mass; documented 11.6x18.3m block inset at east front with plinth.
Anchor = footprint ring vertex-mean (-116.1939868117647, 43.591517970588235), never the NRHP point
(-116.19388252499999, 43.59153390400007).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 7.2 m / total 10.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.68, 0.6, 0.5, 1], roof [0.42, 0.4, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Lettering not modelled; stepped gable is real-depth stacked bands.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 3.20 HELD, cap too-big): documented 38x60 ft inset retained; storefront rebuilt with a distinct centre door, flanking infill panels, narrower shop windows, piers and a storefront band; regularised side fenestration reduced/de-regularised. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000237 Rosedale Odd Fellows Temple (stage-3)
Scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Documented 38x60 ft block is inset in a 524 m2 merged outline; storefront is three dark openings with no door/infill distinction.
footprintProblem: too-big
Evidence: NPS/photo: boxy two-story, parapeted stepped gable and upper front in rock-faced cast stone, row of windows either side of centred IOOF panel, infilled storefront, 38x60 ft plan. Render stepped gable is real-depth and well proportioned, four upper windows/panel present, ashlar texture apt; side fenestration regularised/invented and lower front material undifferentiated. Cap too-big. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Documented 38x60 ft block is inset in a much wider merged outline with an irregular plinth, capping footprint fit
footprintProblem: too-big
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.67,0.59,0.49]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Parapeted stepped gable in real depth, row of four upper windows flanking the centred IOOF panel, infilled storefront, string courses and rock-faced stone texture match the nomination closely. Side windows are generic, lettering is absent, and the too-big outline caps footprint fit at 2.
