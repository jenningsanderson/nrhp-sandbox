---
nrhp_ref: 86003721
name: Museum--Grotto Residence
state: utah
county: washington
city: Springdale
address: SE of Grotto Picnic Area
gers_id: cae4d224-8e01-4783-b857-cea80f93efee
overture_version: 2
status: held
identity_held: true
lon: -112.9515561
lat: 37.25840398
eave_height_m: 3.2
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003721.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003721.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003721
anchor:
  lon: -112.9515561
  lat: 37.25840398
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 0103000000010000000b000000e9899ddfe63c5cc07f95325f14a142409588a6a2e73c5cc06dce1ced13a1424072b2c34ee73c5cc04483b98212a142402bd8eb82e63c5cc06787aefa12a14240316aad1ee63c5cc092de814b11a1424002767f06e53c5cc0868cecef11a14240313f3734e53c5cc0bb29e5b512a142401f477364e53c5cc0eac1ee8513a1424061a92ee0e53c5cc0d736209d15a14240f5d89601e73c5cc0d24bd6f214a14240e9899ddfe63c5cc07f95325f14a14240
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

# 86003721 — Museum--Grotto Residence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

Earliest extant park building 1924, one-story L-shaped 39x32'6, massive red sandstone ashlar stepped lower courses, cedar shingle gable roof stone gable faces, extended rafter tails/purlins, 6-light wood casements, panel doors W/N/E, red brick chimney at gable ridge, front door faces W. Photo p.1 viewed.

## Match decision

cae4d224 'Artist In-Residence Quarters' 107 m2, 63 m from NRHP point SE of Grotto Picnic Area; documented L-shaped 39x32'6 residence - name/position/size convergence. Identity held (renamed use).
Anchor = footprint ring vertex-mean (-112.95155610, 37.25840398),
never the NRHP point [-112.95157306099998, 37.25777186500005]. Footprint 107.2 m2,
dist 62.9 m, score 0.0, name Artist In-Residence Quarters.
Identity held: assumptive/provisional match, flagged for judge.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 3.2 m, total 6.2 m (documented stories/photo
proportions; Overture height 3.515712022781372).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

L-plan made legible as main bar + leg with distinct roofs, regular casements every outer/inner face, W/N/E doors clear of windows, ridge chimney to scale; identity-held unchanged. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven: 'Artist In-Residence Quarters' renamed-use footprint 63 m from point; cache does not prove it is the 1924 Museum--Grotto Residence, so identity-held stays HELD.
footprintProblem: unsure-match
Regression check: Three-window rhythm regular; L-plan weak in silhouette; chimney at ridge documented scale.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Identity-held rule overrides.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven: 'Artist In-Residence Quarters' renamed-use footprint 63 m from NRHP point; cache does not prove it is the 1924 Museum--Grotto Residence, so identity-held stays HELD.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: L-plan now legible as main bar plus leg with distinct roofs, casements regular on outer/inner faces, ridge chimney to scale; no overlaps.
Justification: Identity-held; footprint<3 and mean<3.5, so HELD.
