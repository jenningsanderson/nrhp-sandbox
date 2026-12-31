---
nrhp_ref: '85002758'
name: Garvin County Courthouse
state: oklahoma
county: garvin
city: Pauls Valley
address: Courthouse Sq. and Grant Ave.
gers_id: 8ddf53d3-f484-4058-83d8-97bdfad89abe
overture_version: 2
status: finished
held_reason: null
lon: -97.22218705
lat: 34.74055544
eave_height_m: 12.6
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002758.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002758.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002758
sculpt: sculpt.py
anchor:
  lon: -97.22218705
  lat: 34.74055544
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000067f2cd36374e58c0d470db08d55e41403927f6d03e4e58c07b50ab43c95e41401d8de8433c4e58c0f5087fd0c45e4140dc7580713a4e58c08860c1a2c75e414001fcae63374e58c03189c44ec25e4140e062ea53334e58c076656199c85e4140bbdcbb61364e58c0377d87eccd5e41404a58c0a9344e58c04e29af95d05e414067f2cd36374e58c0d470db08d55e4140
  bbox:
  - -97.222584
  - 34.7403048
  - -97.2218828
  - 34.7408763
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002758 — Garvin County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Three-story approximately square stone Neo-Classical courthouse, rusticated ground floor, partial attic, small metal-clad cupola, four Tuscan columns each side supporting third story over recessed space, centered doorways each side with console brackets, front triangular pediment, water table, balustraded central second-floor windows, one-story annex (detracting, not modelled as main). Photos 1-2 viewed.

## Match decision

Chosen GERS `8ddf53d3-f484-4058-83d8-97bdfad89abe` v2, score 130.0, dist 0.0 m,
area 1971.9 m², sources OpenStreetMap, Microsoft ML Buildings. score130 name+point-in-footprint, 1972m2 diagonal square; confident, annex within footprint not modelled separately.
Anchor = footprint ring vertex-mean (-97.22218705, 34.74055544), never the NRHP point
(-97.22201809799998, 34.74049739000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 45°), roof/tower massing per nomination (see sculpt.py stage-1 comments).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage-2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled (stage-3).

Heights eave 12.6 m / total 14.2 m from nomination form and
photo proportion. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient (or text-only where noted).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3.5/3.5/3/3.5/3.5 = 3.40; Verdict: HELD.
Largest discrepancy: annex within footprint not modelled and front pediment/cupola read weak; roof plane dominates render.
Fix: One-story annex modelled on rear face (placement inferred within complex footprint, flagged), front pediment gable + entablature + thicker front columns, cupola enlarged with glazed band, taller cap and finial, balustrade rails. Roof-plane dominance reduced by pediment/cupola scale.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 85002758 Garvin County Courthouse
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-4 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: annex within footprint not modelled and front pediment/cupola read weak; roof plane dominates render.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Square stone block, rusticated base, columns each side, centered doors and regular bays fit photo. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: cupola present but small; no spurious dormers/chimneys, windows regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: annex placement inferred within complex footprint; pediment/cupola now read.
footprintProblem: complex
