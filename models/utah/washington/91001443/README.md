---
nrhp_ref: 91001443
name: Bradshaw House--Hotel
state: utah
county: washington
city: Hurricane
address: 85 S. Main St.
gers_id: 77344f4b-57cd-48f5-be4d-4ea12ef34549
overture_version: 2
status: finished
lon: -113.28777514
lat: 37.17533309
eave_height_m: 3.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001443.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001443.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001443
anchor:
  lon: -113.28777514
  lat: 37.17533309
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 0103000000010000000f000000bd827ef06b525cc0d930f9556f964240175eee386a525cc020f763496f964240829e17386a525cc01a4e999b6f9642401719d3026a525cc0858ec29a6f96424065fb35fe69525cc049fa0f4471964240d0807a336a525cc07379bd45719642403bc1a3326a525cc0a85e6d7b71964240760767a66a525cc0fc5cc87e719642408e4935a26a525cc0d1a9d0e5729642405ef3aace6a525cc0fb287ee772964240a0b426cc6a525cc0a139a1c673964240ecd56c8a6c525cc05a7336d373964240bd51d0926c525cc08b3155d570964240d5c44cec6b525cc0a37323d170964240bd827ef06b525cc0d930f9556f964240
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: ea8f6149-2df3-4c82-b2e6-053a9bb5b156
  rejudge_agent: 03026fe3-419f-4083-b4d4-f46160b79ded
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 91001443 — Bradshaw House--Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

1906-08 one-and-half-story Victorian Eclectic cross-wing, stone foundation, frame drop siding, c.1912 front porch, 1922 one-story hipped-roof north section, fish-scale/diamond shingle gable ends, dormers east+north roof slopes, 2/2 windows. Photo p.1 viewed (front gable, porch left, dormer).

## Match decision

Score 36.3, 3.7 m, 161 m2 at 85 S Main (documented main floor 1610 sf=150 m2). Accepted.
Anchor = footprint ring vertex-mean (-113.28777514, 37.17533309),
never the NRHP point [-113.28778239499997, 37.17523821700007]. Footprint 160.6 m2,
dist 3.7 m, score 36.3, name None.
Identity not held.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 3.6 m, total 7.6 m (documented stories/photo
proportions; Overture height 6.343497276306152).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

projecting front cross-wing gable at full scale with gable window and fish-scale band, 1922 hipped north section distinctly lower, east/north dormers enlarged and seated into roof, balustraded open porch, chimney to scale. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3/3/2.5/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: Cross-wing front gable and east/north dormers weak/absent; 1922 hipped north section merged into one large roof, losing 1.5-story Victorian silhouette in photo.
footprintProblem: none
Regression check: Porch open on columns (good); windows regular but dormer/gable detail missing at documented scale.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Massing/features below bar despite good footprint.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Roof mass still dominates the 1.5-story walls vs photo, and fish-scale gable detail is only a band; dormers are small.
footprintProblem: none
Regression check: Stage 5 vs 3: projecting front cross-wing gable with gable window, distinctly lower 1922 hipped north section, east/north dormers seated into roof (az90/270), balustraded open porch; windows regular, no overlaps or floating features.
Justification: Mean>=3.5, no category<3, footprint>=3; not identity-held, so PASS.
