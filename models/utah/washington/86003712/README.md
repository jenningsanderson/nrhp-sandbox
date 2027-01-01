---
nrhp_ref: 86003712
name: East Entrance Residence
state: utah
county: washington
city: Springdale
address: E Entrance 150 ft. N of UT 9
gers_id: 58e83e47-2a50-4445-84ea-01f0169d5098
overture_version: 1
status: held
identity_held: true
lon: -112.87673249
lat: 37.23368298
eave_height_m: 3.1
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003712.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003712.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003712
anchor:
  lon: -112.87673249
  lat: 37.23368298
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 01030000000100000009000000fd6c3f741c385cc0ff8bb15deb9d4240c7af69ef1d385cc0f36d6699ea9d4240500cdaf51c385cc0078fdbd4e59d4240d4d9249a1b385cc007753689e69d42402174d0251c385cc0711fb935e99d42405d8f1daf1b385cc0e2c0f572e99d4240e68931fa1b385cc01d4938e3ea9d424027beda511c385cc0b8dfebb5ea9d4240fd6c3f741c385cc0ff8bb15deb9d4240
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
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

# 86003712 — East Entrance Residence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

NPS-Rustic one-story residence 49x28 ft, random ashlar red sandstone stepped lower courses, shake gable roof 2 ft overhang exposed beams/rafter ends, clapboard gable, subsidiary front gable over porch with cyma-curve braces, side gable over W porch, 4-light double casements stone sills/lintels, front/side doors, garage door flush boards, red sandstone chimney. Photo p.1 viewed (long stone facade, porch gable right).

## Match decision

NRHP point offset; residence documented 150 ft N of UT-9, facade S, 49x28 ft (127 m2). 58e83e47 (145 m2) is north of road; named 'East Entrance Ranger Station' 7530bfc2 sits on road edge and is rejected as the office. Identity held.
Anchor = footprint ring vertex-mean (-112.87673249, 37.23368298),
never the NRHP point [-112.87881212599996, 37.23371326300003]. Footprint 145.8 m2,
dist 219.4 m, score 0.0, name None.
Identity held: assumptive/provisional match, flagged for judge.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 3.1 m, total 5.8 m (documented stories/photo
proportions; Overture height None).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

front subsidiary-gable porch and west side porch both open on columns at full scale, regular casements all elevations, garage door, chimney to scale; identity-held unchanged. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven: 145.8 m2 footprint vs documented 49x28 ft (127 m2), 219 m offset, chosen by elimination vs ranger station; cache does not prove identity, stays HELD. West side porch/gable weak.
footprintProblem: unsure-match
Regression check: Windows regular; front porch open on columns, not solid; rear elevation plain but rhythm intact.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Identity-held rule overrides.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Identity unproven: 145.8 m2 footprint vs documented 49x28 ft (127 m2), 219 m offset, chosen by elimination vs ranger station; cache does not prove identity, so identity-held stays HELD.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: front subsidiary-gable porch and west side porch both open on columns, casements regular on all elevations, garage door present, chimney to scale; no solid-porch regression.
Justification: Identity-held; footprint<3, so HELD despite good massing.
