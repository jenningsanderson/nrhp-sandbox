---
nrhp_ref: 88000401
name: Steele, John, House
state: utah
county: washington
city: Toquerville
address: 263 N. Toquerville Blvd.
gers_id: a3c95c36-c4bc-483f-b4ca-a198c918d251
overture_version: 2
status: held
identity_held: true
lon: -113.28566355
lat: 37.25566655
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000401.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000401.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000401
anchor:
  lon: -113.28566355
  lat: 37.25566655
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 01030000000100000005000000f20de08849525cc0a6a43d14bba042403a4a141049525cc061600c9bb7a042407066aa1647525cc0ba49b148b8a04240292a768f47525cc0ff8de2c1bba04240f20de08849525cc0a6a43d14bba04240
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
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

# 88000401 — Steele, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

c.1862 one-story double-parlor vernacular, gable roof, stuccoed adobe walls, roughly symmetrical facade three windows + two doors, original 6/6 sash and front doors, early adobe lean-to left third rear + frame lean-to right two-thirds rear, former full-width porch gone. Photo p.1 viewed (stucco facade, shingle gable roof).

## Match decision

Nearest footprint 13.3 m, score 26.7, 131 m2 at 263 N Toquerville Blvd; next candidates 27 m+. Assumptive address convergence - identity held.
Anchor = footprint ring vertex-mean (-113.28566355, 37.25566655),
never the NRHP point [-113.28547780599996, 37.25567248900006]. Footprint 130.9 m2,
dist 13.3 m, score 26.7, name None.
Identity held: assumptive/provisional match, flagged for judge.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 3.4 m, total 6.2 m (documented stories/photo
proportions; Overture height 3.8095033168792725).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

symmetrical 3-window/2-door facade legible, rear lean-tos split into adobe left-third and frame right-two-thirds shed volumes with rear openings, undocumented chimney removed; identity-held unchanged. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3.5/3/2.5/4/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unproven: assumptive nearest footprint (13.3 m, score 26.7); cache does not prove identity, stays HELD. Documented symmetrical 3-window/2-door facade not clearly legible; lean-tos merged into main roof.
footprintProblem: unsure-match
Regression check: Stucco palette correct; openings sparse/irregular vs double-parlor symmetry; no floating features.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Identity-held; features/footprint <3.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 3.5/3/3/4/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven: assumptive nearest footprint (13.3 m, score 26.7); cache does not prove identity, stays HELD. Documented symmetrical three-window/two-door facade still not clearly legible as such at any azimuth (doors read as dark windows).
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: rear lean-tos split into adobe left-third and frame right-two-thirds shed volumes with rear openings, undocumented chimney removed; openings regular but facade symmetry weak.
Justification: Identity-held; footprint<3 and mean<3.5, so HELD.
