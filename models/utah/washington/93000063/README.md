---
nrhp_ref: 93000063
name: Isom, Samuel and Elizabeth, House
state: utah
county: washington
city: Hurricane
address: 188 S. 100 West
gers_id: 4773efe9-9c86-4de3-88c6-d0c9e5b99635
overture_version: 3
status: held
identity_held: true
lon: -113.29034249
lat: 37.17391195
eave_height_m: 4.0
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000063
anchor:
  lon: -113.29034249
  lat: 37.17391195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 0103000000010000000d000000b3d36aa395525cc0ea4f2c01429642407e33d6a395525cc0d9469792409642400d67237c94525cc0afc7e990409642404307b87b94525cc091ae3ec340964240c6d166e693525cc0fdee67c2409642400893e2e393525cc08a55287744964240de86623c94525cc08a552877449642401327f73b94525cc030664b56459642408a54bda195525cc0eea4cf58459642401f1494a295525cc08ae596564396424030ad97f095525cc08ae5965643964240c56c6ef195525cc0ea4f2c0142964240b3d36aa395525cc0ea4f2c0142964240
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: ea8f6149-2df3-4c82-b2e6-053a9bb5b156
  rejudge_agent: 03026fe3-419f-4083-b4d4-f46160b79ded
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 93000063 — Isom, Samuel and Elizabeth, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

One-and-half-story Victorian Eclectic central block projecting bays, entry in tower base, black stone foundation, medium brown brick dog-tooth/water-table courses, curved brick arches corbelled hoods, south bay 45-degree corners narrow sash, square brick tower SE porch inside corner blind arches dog-tooth, paired brackets, steep pyramidal tower roof weather vane, steep gable/hip roofs fishscale pediments, ridge cresting, two frame hipped porches E turned columns. Photo p.1 viewed (tower left, porches). Granary not in matched footprint - flagged.

## Match decision

Reassigned: nearest ac42e85b (181 m2, E) rejected; 4773efe9 (152 m2, h5.47) pairs with 32ae5e2f granary-scale footprint (30.7 m2) immediately north - documented granary 16x17 ft 12 ft north of NW corner; corner 100W/200S, main floor 1160 sf. Identity held.
Anchor = footprint ring vertex-mean (-113.29034249, 37.17391195),
never the NRHP point [-113.28999278099997, 37.173843645000034]. Footprint 151.7 m2,
dist 31.4 m, score 8.6, name None.
Identity held: assumptive/provisional match, flagged for judge.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 4.0 m, total 10.1 m (documented stories/photo
proportions; Overture height 5.4666666984558105).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

second hipped porch added (two documented), tower blind arches both faces + entry in tower base, bracket/dog-tooth bands, chimney to scale; identity-held unchanged. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Identity unproven: reassigned footprint (31 m, score 8.6) argued from granary pairing; cache evidence does not prove identity, so identity-held stays HELD despite strong tower/porch model.
footprintProblem: unsure-match
Regression check: Tower pyramidal roof + finial at documented scale (not a spire substitution); porches open; window rhythm regular.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Identity-held rule overrides mean at bar.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Identity unproven: reassigned footprint (31 m, score 8.6) argued from granary pairing; cache does not prove identity, so identity-held stays HELD despite mean at the pass bar.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: second hipped porch added, tower blind arches on both faces with entry in tower base, bracket/dog-tooth bands, chimney to scale; pyramidal tower roof with finial is documented silhouette, not a spire substitution; porches open, rhythm regular.
Justification: Identity-held rule overrides a passing mean; footprint<3, so HELD.
