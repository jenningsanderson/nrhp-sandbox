---
nrhp_ref: 92001692
name: Stanworth, Emanuel and Ursella, House
state: utah
county: washington
city: Hurricane
address: 198 S. Main St.
gers_id: 61869b58-ee80-44c6-ae90-45c741da705a
overture_version: 3
status: finished
lon: -113.28842258
lat: 37.17388246
eave_height_m: 4.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001692.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001692.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001692
anchor:
  lon: -113.28842258
  lat: 37.17388246
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 010300000001000000180000007c574e8c76525cc07ffb9529419642405ef9878876525cc0cefa39aa3f9642406474401276525cc021f994ad3f9642409a14d51176525cc086d8aa6e3f9642408995760f75525cc098158a743f964240e8b4b81075525cc04ba654d33f96424006ce63de74525cc07a2af1ca3f9642405f47776b74525cc0384fd08140964240f4064e6c74525cc0ebdf9ae0409642403095c84f74525cc0809f71e1409642404df38e5374525cc02596ef74429642407d8e345d74525cc02596ef74429642409becfa6074525cc08a9ddfe643964240d6eda29e74525cc0601e32e543964240350de59f74525cc0ef62505c4496424076b11f1876525cc08a271653449642404d32721676525cc06cfafdac439642408245347076525cc0437b50ab43964240c306b06d76525cc0c0b6d9b342964240e797778b76525cc0ae79faad429642408878358a76525cc00ef8fc30429642406a1a6f8676525cc04fb9782e42964240acdbea8376525cc0d3f9f02c419642407c574e8c76525cc07ffb952941964240
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 92001692 — Stanworth, Emanuel and Ursella, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

One-and-half-story central block projecting bays E/S/W nearly cruciform, reddish-brown brick, each bay gable decorative shingles + cornice returns, steep asphalt roof, gablets over wider north section, three brick chimneys, SE corner entry under 3-sided porch on Doric columns, two rectangular porches turned columns, SW enclosed porch addition, 1/1 sash, leaded transom over large fixed sash E/S bay ends. Photo p.1 viewed.

## Match decision

Score 35.0, 5.0 m, 175 m2, NW corner 200 South/Main. Accepted.
Anchor = footprint ring vertex-mean (-113.28842258, 37.17388246),
never the NRHP point [-113.28830443399994, 37.17387627800008]. Footprint 175.4 m2,
dist 5.0 m, score 35.0, name None.
Identity not held.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 4.2 m, total 8.6 m (documented stories/photo
proportions; Overture height 4.408362865447998).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3.5/3/3/4/4 = 3.50
Verdict: PASS
Largest discrepancy: One elevation largely blank with a floating-looking porch slab; only one of two/three porches clearly open, decorative shingle gables plain.
footprintProblem: none
Regression check: Cruciform brick massing, 2-3 chimneys and regular sash rhythm present; slab edge is geometry, not painter artifact, but localized.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Borderline pass: mean exactly 3.5, no category <3.
