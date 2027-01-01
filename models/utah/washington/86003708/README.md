---
nrhp_ref: 86003708
name: South Campground Comfort Station
state: utah
county: washington
city: Springdale
address: South Campground at N end of campsite loop
gers_id: 11feae53-63b7-406a-8d5d-c67e9a296a43
overture_version: 1
status: held
identity_held: true
lon: -112.97851908
lat: 37.20525118
eave_height_m: 2.8
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003708.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003708.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003708
anchor:
  lon: -112.97851908
  lat: 37.20525118
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 01030000000100000005000000269b61599f3e5cc07d73243c469a4240b4aed172a03e5cc0acaf09c4469a42404ee6c4c3a03e5cc0e943bc1a459a4240f672e9a99f3e5cc04ec7ad93449a4240269b61599f3e5cc07d73243c469a4240
publishable: false
footprint_problem: unsure-match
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
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: ea8f6149-2df3-4c82-b2e6-053a9bb5b156
  rejudge_agent: 03026fe3-419f-4083-b4d4-f46160b79ded
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 86003708 — South Campground Comfort Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

NPS-Rustic one-story 25'10x15'6, random ashlar red sandstone, water table 18 in, shake gable roof 2 ft overhang exposed purlins/rafters, chevron wood vents in gable ends, 2-pane casement bands under eaves on long facades and gable ends, doors E/W ends and N/S service corridor. Photo p.1 viewed.

## Match decision

NRHP point offset ~580 m east; 11feae53 area 36.4 m2 matches documented 25'10x15'6 (37 m2) almost exactly and sits north of South Campground cluster (N end of loop). Identity held.
Anchor = footprint ring vertex-mean (-112.97851908, 37.20525118),
never the NRHP point [-112.97339681799997, 37.203964367000026]. Footprint 36.4 m2,
dist 579.7 m, score 0.0, name None.
Identity held: assumptive/provisional match, flagged for judge.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 2.8 m, total 4.4 m (documented stories/photo
proportions; Overture height None).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

documented proportions inside trace, regular casement bands both long facades, service/end doors clear of windows, chevron gable vents, water-table course; identity-held unchanged. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven despite area match (36.4 vs 37 m2): 580 m NRHP-point offset with positional argument only; cache evidence does not prove this is the South Campground station, so identity-held stays HELD.
footprintProblem: unsure-match
Regression check: Casement bands regular under eaves both azimuths; roof reads hip-like at gable ends; no floating features.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Identity-held rule overrides otherwise near-bar model.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven despite area match (36.4 vs 37 m2): 580 m NRHP-point offset, positional argument only; cache does not prove identity, so identity-held stays HELD. Model reads squarer/steeper-roofed than the long low photo building.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: casement bands regular on both long facades, chevron gable vents and water-table course added, doors clear of windows; no floating features.
Justification: Identity-held; footprint<3 and mean<3.5, so HELD.
