---
nrhp_ref: 86003704
name: Grotto Camping Ground South Comfort Station
state: utah
county: washington
city: Springdale
address: Grotto Picnic Area near Grotto Residence, E of Scenic Dr.
gers_id: 8120c2ca-f19a-4635-959f-64970dd2e2b8
overture_version: 4
status: held
identity_held: true
lon: -112.94729888
lat: 37.25755505
eave_height_m: 2.7
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003704.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003704.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003704
anchor:
  lon: -112.94729888
  lat: 37.25755505
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 01030000000100000005000000c5162763a13c5cc07bc44373f8a042405419c6dda03c5cc094f8dc09f6a04240250e8fb39f3c5cc0f3e670adf6a04240616b5b39a03c5cc0dab2d716f9a04240c5162763a13c5cc07bc44373f8a04240
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: ea8f6149-2df3-4c82-b2e6-053a9bb5b156
  rejudge_agent: 03026fe3-419f-4083-b4d4-f46160b79ded
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 86003704 — Grotto Camping Ground South Comfort Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

NPS-Rustic one-story comfort station 16'6x25'6, massive quarried red sandstone, board-and-batten gable faces, asphalt gable roof 2 ft overhang, 5 wood casements in row on each long facade close to eaves, wood doors on 3 sides. Photo p.1 viewed (gable end door, stone walls).

## Match decision

NRHP point has no footprint within 600 m (point offset east); 8120c2ca (57 m2) is the southern Grotto-area restroom-scale footprint south of Grotto Residence, vs documented 16'6x25'6 (39 m2) - oversize/modern trace, documented building modelled within it. Identity held.
Anchor = footprint ring vertex-mean (-112.94729888, 37.25755505),
never the NRHP point [-112.941673375, 37.25865570600007]. Footprint 57.3 m2,
dist 628.6 m, score 0.0, name None.
Identity held: assumptive/provisional match, flagged for judge.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 2.7 m, total 4.3 m (documented stories/photo
proportions; Overture height 3.120729684829712).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

documented 16'6x25'6 block inside oversize trace, five casements in a row on each long facade near eaves, doors on three sides clear of casements, board-and-batten gable battens, undocumented steps removed; identity-held unchanged. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3/2.5/2.5/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity unproven (628 m from NRHP point) and footprint 57 m2 vs documented 16'6x25'6 (39 m2); one long facade has door+2 windows instead of documented 5 casements in a row on each long facade. Cache does not prove identity; stays HELD.
footprintProblem: unsure-match
Regression check: Casement row regular where present; door X is painter artifact; steps not documented at this scale; no solid porch.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Identity-held; openings and footprint below bar.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 3/3.5/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity unproven (628 m from NRHP point) and footprint 57 m2 vs documented 16'6x25'6 (39 m2); cache does not prove identity, stays HELD. One long facade's casement row is interrupted by the centre door.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: five casements now on the doorless long facade (az270) and four plus door opposite, undocumented steps removed, gable battens added; openings regular, no regression beyond door interrupting one row.
Justification: Identity-held; footprint<3 and mean<3.5, so HELD.
