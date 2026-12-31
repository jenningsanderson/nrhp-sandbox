---
nrhp_ref: '02000751'
name: First Baptist Church
state: arizona
county: pinal
city: Casa Grande
address: 218 E. Eighth St.
gers_id: ea37c460-5511-418e-a45b-2e51ecd7d202
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.75126798
lat: 32.8809284
eave_height_m: 5.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000751.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000751.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000751
sculpt: sculpt.py
anchor:
  lon: -111.75126798
  lat: 32.8809284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cd0aa07312f05bc005ca5ccfc67040404da9013917f05bc0ca0dd0c7c670404059cae83617f05bc0c65c0828c3704040fb6e5fac14f05bc0ae1a3a2cc3704040de1099a814f05bc05e06add1bc704040f16d556d12f05bc0b10408d5bc704040cd0aa07312f05bc005ca5ccfc6704040
  bbox:
  - -111.7514174
  - 32.8807623
  - -111.7511247
  - 32.8810672
publishable: false
footprint_problem: complex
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

# 02000751 — First Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix (judge scores/verdict in JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

First Baptist Church: Mission Revival stucco on wood frame, jerkin-head gables, gabled nave with front/rear parapets, large entry tower with entries on both sides serving as vestibule, buttresses framing entry and dividing seven-bay side, arched door/window openings, large arched front window (boarded at nomination), arched niche attic vent, 5/5 casements. Photo: tall white tower right, gabled nave left with arched window. No porch - none modelled.

## Match decision

Chosen GERS `ea37c460-5511-418e-a45b-2e51ecd7d202` v1, score 90.0, dist 0.0 m,
area 605.7 m², sources OpenStreetMap, USGS Lidar.
score 90.0 point-in-footprint, area 605.7m2 incl east wing; margin 87.8. L-polygon decomposed nave + east wing + SE tower block.
Next candidate: 656f18f8-772b-4c7a-af74-1feeafd69c40 score 2.2 dist 37.8 m area 112.7 m².
Identity: identity confident.
Anchor = footprint ring vertex-mean (-111.75126798, 32.8809284), never the NRHP point [-111.75123786299997, 32.88084451200007].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at -89.8°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

5. Fix round (stage-5, addressing JUDGE.md largest discrepancy): Shrunk merged footprint model to rectangular nave (26.4x14.5 m) + SE entry tower only, east wing/outbuilding mass dropped; jerkin-head hip roof with front/rear stepped parapets, secondary front arched-transom window, double doors with arched transoms on both tower street sides (proud door slabs legible), tower buttresses, removed invented tower cap box. Regression: seven-bay side/buttresses retained, no spire invented.

Palette WALL [0.93, 0.9, 0.84] texture stucco, ROOF [0.36, 0.33, 0.3], ACCENT [0.15, 0.17, 0.2]
— chosen to read as the documented material, not generic tan.
Heights eave 5.6 m / total 9.8 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000751 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: 605.7 m2 footprint merges nave with east wing/outbuilding-scale mass (nave alone modelled 33.7 m long), so the rectangular church with SE entry tower reads oversize and diffuse
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Mission Revival stucco church: jerkin-head gables, front/rear parapets, large SE entry tower with double doors on both sides and arched transoms, buttresses dividing seven-bay side, large arched front window, secondary arched-transom window, arched niche vent, 5/5 casements. Model has tower, seven side arches, buttresses, large front arch and niche vent, but jerkin heads read as plain gable, only one tower door, secondary front window missing, tower cap box invented, and east wing roof adds a second nave-like mass. Identity point-in-footprint but footprint includes more than the church.

## Regression / detail check
Stage-3 buttresses/tower parapet documented; cap box is undocumented complexity. Windows regular; tower silhouette present, no spire invented.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: merged 605.7 m2 footprint (nave+east wing/outbuilding) with model shrunk inside it; footprint identity remains complex
footprintProblem: complex

### Critique
Rectangular Mission stucco nave plus SE entry tower now reads at documented scale: jerkin-head roof, front/rear stepped parapets, large arched front window plus secondary arched-transom window, double doors with arched transoms on both tower street sides, seven-bay side with buttresses/pilasters. Tower doors are proud slabs and tower mass is blank from some angles.

### Regression / detail check
Regression vs stage-3: east outbuilding mass and invented tower cap removed, seven-bay side/buttresses retained, no spire/porch invented. Detail check: arched openings/niche vent legible, door slabs slightly detached-looking.
