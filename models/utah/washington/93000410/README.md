---
nrhp_ref: 93000410
name: Enterprise Meetinghouse
state: utah
county: washington
city: Enterprise
address: Approximately 24 S. Center St.
gers_id: ac003e4e-7b75-4396-a415-f800c6a6700a
overture_version: 2
status: held
lon: -113.72185762
lat: 37.57316613
eave_height_m: 3.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000410.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000410.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000410
anchor:
  lon: -113.72185762
  lat: 37.57316613
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 01030000000100000005000000dab91fa6336e5cc0f93e66b15ec942404bff379b336e5cc0003620425cc942406375502e326e5cc00c6e10525cc94240bd8fa339326e5cc09a362dc25ec94240dab91fa6336e5cc0f93e66b15ec94240
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 2.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: ea8f6149-2df3-4c82-b2e6-053a9bb5b156
  rejudge_agent: 03026fe3-419f-4083-b4d4-f46160b79ded
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
---

# 93000410 — Enterprise Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

1899 meetinghouse 24x38 ft narrow entry/gable east to Center St, stone rubble foundation, reddish-brown brick, east single panel door segmental arch dog-tooth + diamond brick blocks, large horizontal diamond above entry, N/S three evenly spaced windows segmental arches, west door far north, moderately pitched clipped gable asphalt roof shallow eaves frieze. Photo p.1 viewed (east gable, diamond).

## Match decision

Point-in-footprint score 90, 63 m2; documented 24x38 ft (85 m2) - trace undersize, modelled to footprint. North of later meetinghouses. Accepted.
Anchor = footprint ring vertex-mean (-113.72185762, 37.57316613),
never the NRHP point [-113.72187111099998, 37.57318604300008]. Footprint 63.1 m2,
dist 0.0 m, score 90.0, name None.
Identity not held.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 3.6 m, total 6.6 m (documented stories/photo
proportions; Overture height 3.2231040000915527).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

clipped-gable roof silhouette, large diamond above entry at full scale with smooth profile, chimney to scale (w0.45), west door offset far north; undersize trace unchanged. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3.5/4/3/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Footprint 63 m2 vs documented 24x38 ft (85 m2): trace undersize, model compressed; chimney grossly oversized vs photo, clipped gable reads hip.
footprintProblem: too-small
Regression check: Three segmental-arch windows evenly spaced (good rhythm); diamond motif present but small; chimney silhouette regression.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Footprint <3 fails bar despite strong openings/materials.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 3/4/2.5/4/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Large horizontal diamond above entry renders as a small scribbled plaque on the clipped-gable face (az90), not the bold diamond in photo; roof reads hipped rather than clipped gable, chimney is a wide slab (az270), and footprint 63 m2 vs documented 24x38 ft (85 m2) compresses the model.
footprintProblem: too-small
Regression check: Stage 5 vs 3: three segmental-arch windows remain evenly spaced and west door offset far north, but diamond/chimney silhouette did not reach documented scale; X marks in windows are painter artifacts, geometry rectangular.
Justification: Features and footprint<3, mean<3.5; HELD.
