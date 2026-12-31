---
nrhp_ref: 86003719
name: Zion Nature Center--Zion Inn
state: utah
county: washington
city: Springdale
address: N of South Campground facilities
gers_id: c03a502b-de83-4765-8f55-9aec0597ed3f
overture_version: 3
status: held
lon: -112.98243799
lat: 37.20534787
eave_height_m: 3.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003719.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003719.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003719
anchor:
  lon: -112.98243799
  lat: 37.20534787
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 0103000000010000000f000000a5db12b9e03e5cc02f7ab82e469a42401c0f1192e03e5cc07dfd5aa8469a42400bbec4b3df3e5cc0539852f2459a42409ad76c40df3e5cc094258458479a424094313eccde3e5cc0e294b9f9469a4240b27b97f7dd3e5cc0b14c648b499a42405ea8b2dede3e5cc0166ef9484a9a42404721c9acde3e5cc00f2153e34a9a42404c93ad89e03e5cc0681e65694c9a4240224212ace03e5cc09213dcfe4b9a4240e038df3ee13e5cc0b517d1764c9a42402de7f7a2e23e5cc09a3ee026489a4240f25b19f9e13e5cc01704a09b479a4240f78e1a13e23e5cc0b26c414a479a4240a5db12b9e03e5cc02f7ab82e469a4240
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: ea8f6149-2df3-4c82-b2e6-053a9bb5b156
  rejudge_agent: 03026fe3-419f-4083-b4d4-f46160b79ded
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
---

# 86003719 — Zion Nature Center--Zion Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

NPS-Rustic one-story+basement, roughly Greek cross 56x66 ft, wide clapboard walls, seven massive sandstone piers at front/side corners, shake roof exposed rafter ends, front gable over porch with massive stone piers, rear+small N gables, large single-pane front window, N 7-bay window 4/4 with casements above, S row of five 6-pane casements, double front doors, rubblestone chimney rear. Photo p.1 viewed (front porch, stone piers).

## Match decision

Reassigned by exact name: Overture 'Zion Nature Center' c03a502b (336 m2) ~720 m west of erroneous NRHP point, N of South Campground; documented 56x66 ft Greek-cross. Accepted.
Anchor = footprint ring vertex-mean (-112.98243799, 37.20534787),
never the NRHP point [-112.97434477699994, 37.20575112600005]. Footprint 335.6 m2,
dist 720 m, score 0, name Zion Nature Center.
Identity not held.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 3.6 m, total 7.0 m (documented stories/photo
proportions; Overture height 5.18).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

signature open front porch on massive sandstone piers (seven piers total) under front gable inside trace, double doors + large single pane behind porch, N 7-bay window with casements above, S five casements, regular cross-arm openings, rear chimney to scale. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3/2.5/2/3/3.5 = 2.80
Verdict: HELD
Largest discrepancy: Signature front porch with seven massive sandstone piers is absent/solid-looking projecting block; window bays (7-bay N, five casements S, large front pane) not legible.
footprintProblem: none
Regression check: Cross massing present but porch reads solid, violating open-porch check; sparse irregular openings vs documented bands.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Features/openings below bar despite exact-name footprint.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 3.5/4/3/3/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Signature massive sandstone porch piers are thin cream columns, not the seven massive stone piers of photo/Section 7; clapboard palette reads flat tan-brown vs dark wide clapboard.
footprintProblem: none
Regression check: Stage 5 vs 3: solid porch block replaced by open porch, N 7-bay window band (az90) and S five casements (az270) now legible and regular; pier scale/material is the remaining feature regression vs evidence, no opening irregularity.
Justification: Mean<3.5 with features/materials at floor; HELD until piers are massive sandstone.
