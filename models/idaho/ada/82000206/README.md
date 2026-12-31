---
nrhp_ref: '82000206'
name: Guernsey Dairy Milk Depot
state: idaho
county: ada
city: Boise
address: 2419 State St.
gers_id: 74527ad6-828d-4b1b-a605-181c3ae6b029
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.22016333333333
lat: 43.629303
eave_height_m: 4.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000206.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000206.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000206
sculpt: sculpt.py
anchor:
  lon: -116.22016333333333
  lat: 43.629303
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a165dd3f160e5dc07ee5417a8ad04540481adcd6160e5dc0d6fcf84b8bd045402b69c537140e5dc081069b3a8fd0454012bf620d170e5dc0fc8ba03193d04540a58636001b0e5dc07c7dad4b8dd04540187c9a93170e5dc0a8e0f08288d04540a165dd3f160e5dc07ee5417a8ad04540
  bbox:
  - -116.220398
  - 43.629166
  - -116.219984
  - 43.629492
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000206 — Guernsey Dairy Milk Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-story stuccoed concrete block flat-roofed with low-pitch pent roofs tile...two-story tile-roofed tower on corner...64-foot frontage State, 90 feet Twenty-fifth...boiler room outset rear left, tall square stack"; tower paired round-arched windows, pyramidal tile roof, finial. Photo from north.

## Match decision

Point-in chosen 74527ad6 v2 score90 dist0 area575m2; outline is an L/merged simplification of the documented 19.5x27.4m rectangle, hence wrong-shape; documented-size block inset with plinth, tower at State/25th corner.
Anchor = footprint ring vertex-mean (-116.22016333333333, 43.629303), never the NRHP point
(-116.22015302499995, 43.629353329000025).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 45° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.6 m / total 9.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.86, 0.8, 0.68, 1], roof [0.58, 0.34, 0.24, 1],
accent [0.10, 0.14, 0.18, 1], texture stucco; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Tile panels/discs simplified; garage/loading rear compressed.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/2/2 = 2.6
Verdict: HELD
Largest discrepancy: whole flat roof rendered terracotta tile and the corner tower is too small and short against the photo
footprintProblem: wrong-shape

One-story block, corner tower with paired arched windows and pyramidal cap, and rear stack are present, with a reasonable window rhythm. The L/merged outline is the wrong shape for the documented 19.5x27.4 m rectangle, pent tile roofs have become a full tile slab, and that footprint problem caps the verdict.

Fix round (stage-5, one round, scores/verdict unchanged): flat roof cap now pale/quiet with terracotta only as pent band at eave and tower pyramid; corner tower enlarged/taller with paired arched windows re-seated; main block split to pull SE corner inside outline notch. Wrong-shape cap remains as judged. Plinth cap clipped.

## Re-judge (stage-5)

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: corner tower remains squat against the tall two-story tower in the NPS photo
footprintProblem: wrong-shape

Candidate byte-identical to stage-5. Pale flat roof with terracotta pent band and tower pyramid, paired arched tower windows, stucco block and rear stack verified, overshoots contained; wrong-shape footprint caps the verdict at HELD.
