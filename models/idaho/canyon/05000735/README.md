---
nrhp_ref: '05000735'
name: Lockman, Jacob P. House
state: idaho
county: canyon
city: Nampa
address: 23 9th Ave. N
gers_id: 63c3ae61-bf17-4845-a017-8ce3a62774cc
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.56139675
lat: 43.5824115
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000735.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000735.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000735
sculpt: sculpt.py
anchor:
  lon: -116.56139675
  lat: 43.5824115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009225732cef235dc0051901158eca4540501c40bfef235dc0bd38f1d58eca45409b030473f4235dc0cdea1d6e87ca45409c6b98a1f1235dc0344c6da983ca4540bd546ccceb235dc0e833a0de8cca4540825660c8ea235dc0b9e34d7e8bca4540bfd6a546e8235dc004e5b67d8fca45403a765089eb235dc073bc02d193ca45409225732cef235dc0051901158eca4540
  bbox:
  - -116.561795
  - 43.582143
  - -116.561052
  - 43.582636
publishable: false
footprint_problem: too-big
footprintProblem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000735 — Lockman, Jacob P. House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Section 7: "substantial two-and-a-half-story American Foursquare... raised, sandstone foundation with brick upper walls... quoins made from white terra cotta bricks... primary facade faces southwest... full-length front porch, supported by simple Tuscan columns. A pediment pierces the roofline of the porch. A full-length, covered balcony... centrally-placed front door is flanked by two large, cottage windows... asphalt-shingled, hipped roof with belcast eaves... centrally placed, hipped-roof dormer... northwest side... large chimney... three one-over-one windows each story... southeast... projecting bay window with a copper roof... rear one-story projection." Interior 4,700 sq ft on four levels.

## Match decision

Nearest candidate 19.7m from point but 1,159.1m2 OSM polygon spanning the whole lot/block, ~10x the ~110m2 floor plate implied by 4,700sqft/4 levels. Merged/overscale footprint; documented foursquare block inset at anchor, flagged too-big. Address/point identity itself is strong.
Candidate 63c3ae61-bf17-4845-a017-8ce3a62774cc v1, score 20.3, dist 19.7m, area 1159.1m2, evidence ['dist 19.7m'].
Anchor = footprint ring vertex-mean (-116.56139675, 43.5824115), never the NRHP point [-116.56163116999994, 43.58263815300006].

## Model / stages / palette / heights

1. Massing: 10.6x10.0m block in footprint frame (u at -45°), roof form per evidence.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.46, 0.27, 0.21, 1], roof [0.24, 0.23, 0.22, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture brick; eave 7.6m / total 10.6m.

Gaps: Checkered Flemish bond and plus-sign chimney ornament not modelled; hipped dormers approximated with gable dormer primitive; exact footprint dimensions inferred from floor area, not stated; rear projection same brick as main block.

## Fix round (stage 5)

Judge (stage 3): Scores: 3.5/3.5/3.5/3.5/1.5 = 3.1; Verdict: HELD; Largest discrepancy: Footprint is a 1159m2 lot polygon ~10x the house; porch/balcony balustrades missing.; footprintProblem: too-big

Fix: Porch and balcony balustrades added on front and both sides at both tiers; copper-roofed SE bay given hipped cap. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: Footprint is a 1159m2 lot polygon ~10x the house (too-big, footprint fit 1.5 cap); documented foursquare inset at anchor. Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Judge reviews

Scores: 3.5/3.5/3.5/3.5/1.5 = 3.1
Verdict: HELD
Largest discrepancy: Footprint is a 1159m2 lot polygon ~10x the house; porch/balcony balustrades missing.
footprintProblem: too-big

Final scores: 3/3.5/3.5/3.5/1.5 = 3.0
Verdict: HELD
Largest discrepancy: Footprint is a 1159m2 lot polygon ~10x the house; hip roof far too steep/tall vs shallow photo roof.
footprintProblem: too-big
