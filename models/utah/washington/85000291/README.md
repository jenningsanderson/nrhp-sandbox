---
nrhp_ref: 85000291
name: Leeds Tithing Office
state: utah
county: washington
city: Leeds
address: SW Corner 100 West and 100 North
gers_id: 77fc0d3f-e6d7-48ee-a8df-cb945d6c60c4
overture_version: 2
status: held
identity_held: true
lon: -113.3629811
lat: 37.23622518
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000291.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000291.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000291
anchor:
  lon: -113.3629811
  lat: 37.23622518
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 01030000000100000005000000fad0aa3b3b575cc069215c5c3e9e42405e20521d3c575cc040321d3a3d9e42407df77dee3a575cc04d5cd8e43a9e424018a8d60c3a575cc0e18b40063c9e4240fad0aa3b3b575cc069215c5c3e9e4240
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: ea8f6149-2df3-4c82-b2e6-053a9bb5b156
  rejudge_agent: 03026fe3-419f-4083-b4d4-f46160b79ded
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 85000291 — Leeds Tithing Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

One-story stone rectangular 19x30 ft, gable roof, chimney east end, coursed ashlar, quoin-like corner stones, wide returning cornice (Greek Revival). Door+window south, two windows east facing main road, one window west, off-center door north; 6/4 sash, red sandstone lintels, main south door deep-set with stone steps. Photo p.1 viewed (gable end + stone fence).

## Match decision

Reassigned: nearest candidates 1db7a67c (114 m2, 9.5x12 m) and a435f3ac (95 m2) rejected as too large for documented 19x30 ft (5.8x9.1 m, 53 m2); 77fc0d3f is 6.1x10.1 m, 62 m2, 23.1 m from NRHP point at SW corner of 100 West/100 North - size+corner convergence. Identity held (assumptive).
Anchor = footprint ring vertex-mean (-113.36298110, 37.23622518),
never the NRHP point [-113.36300960699998, 37.23648598700004]. Footprint 62.0 m2,
dist 23.1 m, score 16.9, name None.
Identity held: assumptive/provisional match, flagged for judge.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 3.4 m, total 6.0 m (documented stories/photo
proportions; Overture height 5.504950523376465).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

lower photo-true roof pitch, east chimney to scale (w0.5), quoin corner stones, documented openings regularised with no overlaps; identity-held unchanged. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unproven: reassigned 62 m2 footprint vs documented 19x30 ft (53 m2), 23 m from point; cache evidence does not prove this footprint is the tithing office, so identity-held stays HELD. Roof also steep/tall vs photo.
footprintProblem: unsure-match
Regression check: Window/door rhythm regular at both azimuths; X/bowtie in door glass is painter artifact, geometry rectangular; no floating features; chimney at documented scale-ish.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Identity-held rule overrides; footprint <3.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven: reassigned 62 m2 footprint vs documented 19x30 ft (53 m2), 23 m from NRHP point; cache Photos/Section 7 do not prove this footprint is the Leeds Tithing Office, so identity-held stays HELD. Roof still tall/steep vs photo.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: roof pitch lowered (total height 6.0 to 5.35 m), chimney to scale, quoin corners added; door/window rhythm regular, no overlaps or floating features; X in door glass is painter artifact.
Justification: Pass bar mean>=3.5, no category<3, footprint>=3; identity-held rule overrides and footprint<3, so HELD despite improved model.
