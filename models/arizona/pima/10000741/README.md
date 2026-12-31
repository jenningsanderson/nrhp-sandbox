---
nrhp_ref: '10000741'
name: First Joesler House
state: arizona
county: pima
city: Tucson
address: 3408 E. Fairmount St
gers_id: e0a448ad-7c77-4c34-883e-f4591e266bf7
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 32.7 nearest assumptive, footprint partial;
  Photos not digitized, text-only evidence'
lon: -110.92057763
lat: 32.24135881
eave_height_m: 4.2
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000741.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000741.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000741
sculpt: sculpt.py
anchor:
  lon: -110.92057763
  lat: 32.24135881
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000005638e2febba5bc03d4679e6e51e4040b7aba11eecba5bc0ea471ee3e51e4040994ddb1aecba5bc05c51ef4ee31e4040dbcf7355eaba5bc0980d7c56e31e404047109d54eaba5bc0ceb0ac8fe21e40400b9cc7bce9ba5bc08cef3092e21e40408819d0c1e9ba5bc0ba4db857e61e4040d0ae8c57eaba5bc0fb0e3455e61e4040054f2157eaba5bc007ebff1ce61e4040cfc2f92febba5bc0b4eca419e61e404005638e2febba5bc03d4679e6e51e4040
  bbox:
  - -110.9206616
  - 32.2412891
  - -110.9205162
  - 32.2414045
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: score 32.7 nearest assumptive, footprint
    partial; Photos not digitized, text-only evidence'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000741 — First Joesler House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix round complete, awaiting independent re-judge. Judge stage-3 scores in JUDGE.md; no new scores claimed.

## Evidence

First Joesler House 1930: primarily one-story white rough stucco, red clay Mission-tile pitched roofs varied heights, projecting front-gabled/hipped wings with courtyards between, central living room highest hipped roof, single second-story studio tower SW of living wing hipped + wrought-iron weathervane, exterior stucco stair to studio, rust wood double-hung/casements, arched openings west bedroom wing, plain east wall grouped windows. Section 7 read; Photos stub, text-only.

## Match decision

Chosen GERS `e0a448ad-7c77-4c34-883e-f4591e266bf7` v2, score 32.7, dist 7.3 m,
area 135.1 m², sources OpenStreetMap, Microsoft ML Buildings. identity_held: score 32.7 (<34), dist 7.3m nearest, area 135.1m2 (partial/main block; house wings compressed into footprint); 151m2 candidate 20.6m west rejected as neighbouring house, size/address convergence assumptive nearest<=25m.
Second candidate: score 26.7, dist 13.3 m, area 6.9 m², GERS d2b74eac-9fee-4e17-a2a7-ecd1743c227f.
Anchor = footprint ring vertex-mean (-110.92057763, 32.24135881), never the NRHP point
(-110.92050486099998, 32.24122411800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0°, modelled 13×12 m
   envelope, shrunk/offset within footprint where noted), roof form per evidence.
2. Openings/features: bay rhythm, doors/windows/porches/towers as documented;
   openings sit on modelled walls, walls/roofs panelized.
3. Refinement: parapet/coping/bands, chimneys only where documented, porch/balcony
   attached and legible, dark glass accent; no unevidenced dormers/signage.

5. Fix round (stage-5): projecting west/east wings separated from recessed central living by real courtyard voids (paving, low walls, arch lintels) inside partial footprint, exterior stair in west court, studio tower within total height; identity_held/partial footprint unchanged; regression: white stucco/red tile/arched west/grouped east retained.

Palette WALL=[0.94, 0.91, 0.85, 1]; ROOF=[0.56, 0.27, 0.17, 1]; ACCENT=[0.07, 0.10, 0.12, 1]; texture "stucco" — from documented
materials in Evidence. Heights eave 4.2 m / total 7.2 m from nomination
stories/dimensions and text proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 10000741 (Pima County, tranche az7-1)

Separate critical judge, never sculptor. Evidence: nomination Section 7 /
substitute text in sculptor cache and README; nomination Photos PDF is a
not-digitized stub for this tranche, so the model is text-led and no photo
comparison was possible — evidence limit labelled. Render of candidate.gltf
viewed (pipeline/render_gltf_png.py) and compared with text/palette.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/3.5/4/2 = 3.10
Verdict: HELD
Largest discrepancy: identity_held partial footprint (135.1 m2, score 32.7); wings/courtyards compressed into main-block footprint
footprintProblem: too-small

Critique: White stucco, red Mission tile, varied gable/hip roofs, highest central living hip, studio tower with weathervane and exterior stair are present; courtyards between projecting wings are lost in compression. Footprint capped honestly for partial/assumptive identity.

Regression/detail check: Arched west openings and grouped east windows regular; weathervane documented. No invented chimneys/dormers/signage.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7/substitute text in cache-az7-1 and README; Photos PDF not-digitized stub, text-led, no photo comparison. Candidate render viewed vs stage-3 render; materials from palette/README (renderer texture-blind). Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3/3.5/4/2 = 3.20
Verdict: HELD
Largest discrepancy: identity_held partial footprint (135.1 m2, score 32.7); wings/courtyards compressed into main-block footprint
footprintProblem: too-small

Critique: Projecting wings now separated by real courtyard voids, white stucco/red Mission tile, varied gable/hip roofs, studio tower with weathervane; exterior stair and arched west openings weakly legible, grouped east windows regular. Footprint cap unchanged and honest.

Regression check: Regression vs stage-3: courtyard voids added per evidence without losing tower/roofs/opening rhythm; no invented chimneys/dormers/signage; compression, not complexity, remains defect.
