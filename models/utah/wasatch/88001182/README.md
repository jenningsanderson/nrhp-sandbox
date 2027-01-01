---
nrhp_ref: 88001182
name: Huber, John, House and Creamery
state: utah
county: wasatch
city: Midway
address: Off Snake Creek Rd.
gers_id: 76964e58-a793-45ab-8db3-15fc318f0c25
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.49928116666666
lat: 40.54216503333333
eave_height_m: 3.3
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001182
anchor:
  lon: -111.49928116666666
  lat: 40.54216503333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004d4fb39bf4df5bc08a22a46e67454440ee8b95e2f4df5bc0ef1b5f7b66454440713f3b3bf4df5bc01f16c506664544407d186bc9f4df5bc0bb849e2864454440c5b35fd2f3df5bc0af946588634544406c9ca800f3df5bc0ae2cd159664544404d4fb39bf4df5bc08a22a46e67454440
  bbox:
  - -111.4993216
  - 40.5421
  - -111.4992067
  - 40.542219
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001182 — Huber, John, House and Creamery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1878 John Huber House: one-story frame hall-parlor house, gable roof, board-and-batten walls, symmetrical facade doorway flanked by two windows, pot-rock foundation, balloon frame infilled with soft-fired brick, one-story lean-to on north side with clapboard siding, front porch removed; c.1880s 1.5-story pot-rock creamery is second building, NOT modelled. Photos p.1 viewed (northeast corner, deteriorated house). Section 7 read.

## Match decision

REASSIGNED/pair convergence: candidates 76964e58 (69 m2, 45.7 m) and e8e4bd60 (53 m2, 57.2 m) west-northwest form house+creamery pair at farmstead scale; chosen larger southern trace for house, creamery trace not modelled. Identity held (distance, score 0).
Anchor = footprint ring vertex-mean (-111.49928116666666, 40.54216503333333),
never the NRHP point [-111.49883717399996, 40.542000726000026]. Footprint 69.2 m2,
dist 45.7 m, score 0.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.3 m, total 5.8 m. Eave 3.3/ridge 5.8 m one-story hall-parlor; Overture height 2.15 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Board-and-batten strips on all house walls, horizontal clapboard bands on lean-to, pot-rock foundation band. Creamery second building not modelled (outside this trace; flagged). FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 88001182 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Hall-parlor gable house with lean-to reads, but board-and-batten is strips on one face only and house/creamery pair trace is reassigned 45.7 m away, creamery unmodelled.
footprintProblem: unsure-match

Fix instructions: Confirm pair traces, board-and-batten all walls, clapboard lean-to, pot-rock foundation; flag creamery as second building.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Hall-parlor gable house and lean-to read, but board-and-batten is strip-like and creamery second building is absent vs photo/Section 7.
footprintProblem: unsure-match
Regression check: Windows regular; siding strips overlap lean-to; no floating features; silhouette acceptable.
Justification: Clapboard palette plausible; reassigned pair trace 45.7 m away identity unproven, footprint fit below bar.
