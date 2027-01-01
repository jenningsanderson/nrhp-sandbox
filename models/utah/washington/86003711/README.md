---
nrhp_ref: 86003711
name: East Entrance Checking Station
state: utah
county: washington
city: Springdale
address: Island in middle of UT 9
gers_id: ca0a54b3-72f2-4e73-b9b4-3cd9fe059ad8
overture_version: 1
status: held
identity_held: true
lon: -112.87537173
lat: 37.23331465
eave_height_m: 2.9
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003711.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003711.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003711
anchor:
  lon: -112.87537173
  lat: 37.23331465
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 010300000001000000050000004a6e5ee605385cc0d6236827de9d4240df2a99ad06385cc036ea211add9d4240869d184806385cc0a749df5adc9d42402781728005385cc047832568dd9d42404a6e5ee605385cc0d6236827de9d4240
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: ea8f6149-2df3-4c82-b2e6-053a9bb5b156
  rejudge_agent: 03026fe3-419f-4083-b4d4-f46160b79ded
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 86003711 — East Entrance Checking Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

NPS-Rustic one-story checking station 14x10 ft on island in UT-9, long facades parallel to road, red sandstone rock-faced ashlar stepped lower courses, wood-shake gable roof eaves 2'6 over beams/braces, clapboard gable ends E/W, 6-light double casements on E/W facades, panel door each street facade N/S, red sandstone chimney. Photo p.1 viewed.

## Match decision

NRHP point ~700 m east of actual east entrance; ca0a54b3 named 'Zion Canyon National Park East Entrance', 18.2 m2 (documented 14x10 ft=13 m2 plus canopy trace), at entrance island. 2e0388f4 (13.8 m2, south) rejected as unnamed secondary booth. Identity held.
Anchor = footprint ring vertex-mean (-112.87537173, 37.23331465),
never the NRHP point [-112.86900488099997, 37.233688243000074]. Footprint 18.2 m2,
dist 701.0 m, score 0.0, name Zion Canyon National Park East Entrance.
Identity held: assumptive/provisional match, flagged for judge.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 2.9 m, total 5.4 m (documented stories/photo
proportions; Overture height None).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

chimney to scale (w0.48, top 5.0), symmetrical street facades door flanked by windows with no overlap, double casements on gable facades, eave brackets, steps removed; identity-held unchanged. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven: named entrance footprint (18.2 m2 vs documented 14x10 ft/13 m2) could be a later booth; cache does not prove historic identity, so identity-held stays HELD. Chimney oversized.
footprintProblem: unsure-match
Regression check: Door/window rhythm regular both street facades; chimney silhouette too large vs photo; X in door is painter artifact.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Identity-held; footprint <3.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Identity unproven: named entrance footprint (18.2 m2 vs documented 14x10 ft/13 m2) could be a later booth; cache does not prove historic identity, so identity-held stays HELD.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: chimney reduced to scale, street facades now symmetrical door flanked by two windows, double casements on gable facades, steps removed; rhythm regular both azimuths.
Justification: Identity-held rule overrides; footprint<3, so HELD.
