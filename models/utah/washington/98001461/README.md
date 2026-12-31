---
nrhp_ref: 98001461
name: Graff, George and Bertha, House
state: utah
county: washington
city: Santa Clara
address: 2865 Santa Clara Dr.
gers_id: bf3bed7b-95cb-4945-8f4d-af034af566e2
overture_version: 3
status: held
lon: -113.65092293
lat: 37.13220485
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001461.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001461.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001461
anchor:
  lon: -113.65092293
  lat: 37.13220485
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 01030000000100000005000000d9f225afa9695cc0f9b4d48beb904240e5e896c2a8695cc088ff2a76ea904240c84851c2a7695cc0696a7ea1ec904240f1f274aea8695cc0da1f28b7ed904240d9f225afa9695cc0f9b4d48beb904240
publishable: false
footprint_problem: too-small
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

# 98001461 — Graff, George and Bertha, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

1908 single-story adobe hall-parlor ~32x32 ft, gable front + pitched/hipped rear ells, segmental arches front door+2 windows north, 2 east, 2+door west, square heads south, 2/2 sash transom front door, steep complex roof ridges 20 ft, two chimneys, ceilings 10'4. Photo p.1 viewed (brick/adobe facade, steep roof).

## Match decision

Named, 1.8 m, score 58, 57 m2 trace vs documented ~32x32 ft - trace is front portion; modelled documented form within trace. Accepted.
Anchor = footprint ring vertex-mean (-113.65092293, 37.13220485),
never the NRHP point [-113.65094783999996, 37.13224874000008]. Footprint 56.5 m2,
dist 1.8 m, score 58.0, name George and Bertha Graff House.
Identity not held.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 3.6 m, total 6.8 m (documented stories/photo
proportions; Overture height 8.295798301696777).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

rear ells modelled within front-portion trace (hipped ell + low flat slab/parapet section), documented opening counts per face, both chimneys seated and to scale; trace still front portion only. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3/4/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Footprint 56.5 m2 is only front portion vs documented ~32x32 ft hall-parlor with rear ells; complex rear roof/ells missing.
footprintProblem: too-small
Regression check: Segmental-arch front door+2 windows regular and photo-true; two chimneys at scale; rear massing truncated by trace.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Footprint <3 fails bar.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Footprint 56.5 m2 is only the front portion vs documented ~32x32 ft hall-parlor with rear ells; rear ells are compressed inside the undersize trace.
footprintProblem: too-small
Regression check: Stage 5 vs 3: hipped rear ell plus low slab/parapet section added, documented opening counts per face, both chimneys seated and to scale; segmental-arch front rhythm regular, no overlaps.
Justification: Footprint<3 (too-small trace) and mean<3.5; HELD.
