---
nrhp_ref: 99000214
name: Reber, Frederick, Jr., and Mary F., House
state: utah
county: washington
city: Santa Clara
address: 3334 Hamblin Dr.
gers_id: 5581ede0-ca9f-4349-8163-4ed78746bc97
overture_version: 3
status: held
lon: -113.66058372
lat: 37.1338541
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000214.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000214.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000214
anchor:
  lon: -113.66058372
  lat: 37.1338541
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 01030000000100000007000000e341695e446a5cc02b6c06b8209142404e82925d446a5cc02f09617f2391424058f32dbd476a5cc059880e812391424058f32dbd476a5cc02433cd2a2291424087fe64e7486a5cc02433cd2a22914240525ed0e7486a5cc07e6a61bb20914240e341695e446a5cc02b6c06b820914240
publishable: false
footprint_problem: merged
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
    iteration continues
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: ea8f6149-2df3-4c82-b2e6-053a9bb5b156
  rejudge_agent: 03026fe3-419f-4083-b4d4-f46160b79ded
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
---

# 99000214 — Reber, Frederick, Jr., and Mary F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

Classical stone hall-parlor, stone foundation, wood-shingle gable roof, native sandstone random ashlar, four-bay symmetrical facade two central entries covered concrete Bungalow porch hipped wide overhang square piers sandstone plinths, 2/2 sash, coupled window east gable, central chimney; rear lean-to additions sandstone-faced, incorporated stone granary NW under larger roof, garage west. Photo p.1 viewed (stone house behind trees).

## Match decision

Reassigned by exact name: 5581ede0 'Frederick, Jr., and Mary F. Reber House' 202 m2, 71 m west of NRHP point; point-in/near candidates ca82/9a5a rejected as neighbours. Complex trace includes rear additions/granary/garage west. Accepted.
Anchor = footprint ring vertex-mean (-113.66058372, 37.13385410),
never the NRHP point [-113.65978011199996, 37.13376294600005]. Footprint 201.7 m2,
dist 71.3 m, score 20.7, name Frederick, Jr., and Mary F. Reber House.
Identity not held.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 3.6 m, total 6.8 m (documented stories/photo
proportions; Overture height 2.8158977031707764).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

merged trace split into hall-parlor house (4-bay facade, Bungalow porch on square piers with plinths), rear lean-to with regular openings, separate granary and flat-slab/parapet garage volumes with gaps, coupled east-gable window, central chimney to scale. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 2.5/3/3/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: 202 m2 complex trace merges house with rear additions, incorporated granary and west garage into one very long bar; hall-parlor identity diluted.
footprintProblem: merged
Regression check: Porch open on piers (good) but long blank rear wall breaks bay rhythm; massing silhouette far longer than photo house.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Massing/footprint <3; merged trace.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: 202 m2 complex trace still merges hall-parlor house with rear additions, incorporated granary and west garage; splitting volumes inside it does not fix footprint fit.
footprintProblem: merged
Regression check: Stage 5 vs 3: merged bar split into house with 4-bay facade and Bungalow porch on square piers with plinths, rear lean-to, and separate granary/garage volumes with gaps; coupled east-gable window and central chimney to scale; openings regular, porch open.
Justification: Footprint<3 (merged trace) and mean<3.5; HELD.
