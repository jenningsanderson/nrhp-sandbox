---
nrhp_ref: '82000240'
name: Schreiber, Adolph, House
state: idaho
county: ada
city: Boise
address: 524 W. Franklin St.
gers_id: 7b33cdde-6005-4b54-986e-81c25e63a0a1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.19631767857143
lat: 43.619127250000005
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000240.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000240.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000240
sculpt: sculpt.py
anchor:
  lon: -116.19631767857143
  lat: 43.619127250000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000000f70f728920c5dc05197d6f03ecf4540fca5457d920c5dc0c2f693313ecf4540b6fc1b0f910c5dc0286618d23ccf4540cee2c5c2900c5dc06f12de793dcf4540fe0a3e72900c5dc0f338b12c3dcf4540ec2c1fee8f0c5dc01c28f04e3ecf4540b04280c28f0c5dc09f7cd5253ecf4540755b7dd08e0c5dc038f3ab3940cf4540fe3e88098f0c5dc00398327040cf454016e016878e0c5dc044c93f8e41cf4540e63e390a900c5dc0131159ff42cf45405d2a8073900c5dc09d84d21742cf4540aa7f10c9900c5dc097db076a42cf4540d9fd744d920c5dc0bc0512143fcf45400f70f728920c5dc05197d6f03ecf4540
  bbox:
  - -116.196441
  - 43.6190436
  - -116.1961992
  - 43.6192321
publishable: false
footprint_problem: wrong-shape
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

# 82000240 — Schreiber, Adolph, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-story, rectangular planned, neo-classical revival house" "front porch ... full-width, single-story portico crossing the narrow gabled end" Doric columns, second-story balcony, double doors both levels, round-arched gable window, side entrance porch, rear extension. Photo view from southwest.

## Match decision

Chosen 7b33cdde v2 dist1.1 area217m2 irregular outline including rear extension; 597506e9 adjacent house rejected. Outline shape only approximates porch/extension notches.
Anchor = footprint ring vertex-mean (-116.19631767857143, 43.619127250000005), never the NRHP point
(-116.19624117799998, 43.619103205000044).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 6.6 m / total 10.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.84, 0.76, 1], roof [0.44, 0.41, 0.37, 1],
accent [0.10, 0.14, 0.18, 1], texture stucco; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Balcony balusters simplified to rail; apartment conversion interior not modelled.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 3.20 HELD, cap wrong-shape): wall texture corrected from clapboard to stucco; blank rear extension fenestrated on rear and both sides; side entrance porch given columns and a door. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000240 Schreiber, Adolph, House (stage-3)
Scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Irregular footprint only approximates porch/extension notches; rear extension is blank-sided and stucco is textured as clapboard.
footprintProblem: wrong-shape
Evidence: NPS/photo: two-story rectangular neo-classical house, full-width single-story portico across narrow gabled end, Doric columns, second-story balcony, double doors both levels, round-arched gable window, side entrance porch, rear extension. Render captures portico/balcony/double doors/arch well; side windows regularised 3x2, rear extension fenestration absent. Cap wrong-shape. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Irregular outline only approximates the porch/extension notches, capping footprint fit at 2
footprintProblem: wrong-shape
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.89,0.84,0.76]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Narrow gabled end with full-width single-story portico, second-story balcony with rail, round-arched gable window, double doors at both levels, side entrance porch with pediment and rear extension all read against the nomination. Side openings are generic regular sash and stucco is flat, keeping openings and materials at 3.
