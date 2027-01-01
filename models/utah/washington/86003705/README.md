---
nrhp_ref: 86003705
name: Grotto Camping Ground North Comfort Station
state: utah
county: washington
city: Springdale
address: Grotto Picnic Area near Grotto Residence E of Scenic Dr.
gers_id: 96d67335-c257-491a-9494-cf000e216f8d
overture_version: 1
status: held
identity_held: true
lon: -112.94950832
lat: 37.25901165
eave_height_m: 2.7
total_height_m: 4.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003705.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003705.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003705
anchor:
  lon: -112.94950832
  lat: 37.25901165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 01030000000100000005000000654bfb8bc53c5cc0e08dbbf726a14240f5c3639ac43c5cc0344a97fe25a142408498f0f0c33c5cc0927aaa9e27a14240bf7ff3e2c43c5cc03fbece9728a14240654bfb8bc53c5cc0e08dbbf726a14240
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

# 86003705 — Grotto Camping Ground North Comfort Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

NPS-Rustic one-story 13x26 ft, large red sandstone blocks stepped lower courses, asphalt gable roof exposed purlins/rafter tails 2 ft eaves, flushboard gable faces, 5 casements in row each long elevation near eaves, panelled doors with projecting wood screens at 2 entrances. Photo p.1 viewed.

## Match decision

NRHP point offset; 96d67335 (39.6 m2) is north of Grotto Residence (north comfort station position), documented 13x26 ft (31 m2). Identity held.
Anchor = footprint ring vertex-mean (-112.94950832, 37.25901165),
never the NRHP point [-112.94326750399995, 37.25926043000004]. Footprint 39.7 m2,
dist 685.0 m, score 0.0, name None.
Identity held: assumptive/provisional match, flagged for judge.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 2.7 m, total 4.2 m (documented stories/photo
proportions; Overture height None).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

documented 13x26 ft block inside trace, five casements on each long elevation near eaves (blank walls fixed), end doors with projecting screens, rafter-tail brackets, steps removed; identity-held unchanged. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3.5/2/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: Identity unproven (685 m offset) and long elevations are largely blank red wall with a door panel, missing documented 5 casements in a row on each long elevation near eaves. Cache does not prove identity; stays HELD.
footprintProblem: unsure-match
Regression check: Blank long walls break documented bay rhythm; end windows regular; X artifacts are renderer, not geometry.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Identity-held; openings <3.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Identity unproven (685 m NRHP-point offset, 39.6 m2 trace vs documented 13x26 ft/31 m2); cache does not prove this is the North Comfort Station, so identity-held stays HELD.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: blank long walls fixed with five regular casements near eaves on both long elevations, end doors with projecting screens, steps removed; no irregular/overlapping openings.
Justification: Identity-held rule overrides; footprint<3, so HELD despite strong openings.
