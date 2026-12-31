---
nrhp_ref: '100010901'
name: Riggins High School
state: idaho
county: idaho
city: Riggins
address: 121 N. Main Street
gers_id: 64c0d89a-82e8-4d00-810a-b5fb27835f73
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.31489996666666
lat: 45.42288238333333
eave_height_m: 5.5
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010901.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010901.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010901
sculpt: sculpt.py
anchor:
  lon: -116.31489996666666
  lat: 45.42288238333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ca0fa67224145dc06cf9371e22b6464062ae563728145dc0887c3c9924b64640447b061e29145dc00c95dae621b64640b60b72bc27145dc06c89a6fd20b646402737e56528145dc04386fa021fb646401c08c90226145dc0324f53701db64640ca0fa67224145dc06cf9371e22b64640
  bbox:
  - -116.3150096
  - 45.4227734
  - -116.3147246
  - 45.4229919
footprint_problem: wrong-shape
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010901 — Riggins High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Idaho SHPO nomination (NPS Text/Photos not digitized, placeholder PNGs) Section 7 + photos viewed: 1940 wood-clapboard school, raised concrete basement, side-gable standing-seam metal roof, projecting enclosed entry vestibule on SE facade with double doors + 5-light transom, two 6-over-6 windows flanking entry, bands of tall 9-over-9 windows on NE (4+3) and SW (4+4) gable-end facades, louvered gable vents, one-story concrete-block rear addition c.1970 with low gable roof.

## Match decision

Chosen GERS 64c0d89a-82e8-4d00-810a-b5fb27835f73 v2, score 90.0, dist 0.0 m, area 292.3 m2, Overture 2026-12-16.0. Point-in-footprint score 90; irregular 292 m2 outline includes rear addition, so plan is wrong-shape vs rectangular school; main block + vestibule + rear addition placed inside outline extents.
Anchor = footprint ring vertex-mean (-116.31489996666666, 45.42288238333333), never the NRHP point
(-116.31486099999995, 45.42281600000007).
Footprint problem: wrong-shape.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 45°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 5.5 m / total 7.5 m from nomination form,
documented dimensions and photo proportion.
Wall [0.88, 0.86, 0.8, 1], roof [0.32, 0.34, 0.36, 1], accent [0.08, 0.11, 0.14, 1], texture clapboard.
Gaps: SHPO PDF cached as 100010901-SHPO.pdf (history.idaho.gov); basement windows boarded, modelled plain; Mapillary not used.

## Stage 5 fix (2026-12-31, after HELD stage-3 judge 3/2/3/4/2 = 2.80)

Tall regular 9-over-9 window bands with plain muntin grid on both gable ends (NE group of four + three singles; SW two groups of four), louvered vents reset, roof pitch lowered (total 8.2 to 7.5 m). Footprint still wrong-shape (irregular outline incl. rear addition); model stays inside outline extents, not expanded to merged area.
footprintProblem: wrong-shape. Candidate equals `rounds/stage-5.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.

## Judge reviews

Judged: rounds/stage-3.gltf (independent judge, 4 rotations vs nomination text/photos)
Scores: 3/2/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Tall 9-over-9 window bands on both gable ends are largely missing/irregular and roof pitch is overstated
footprintProblem: wrong-shape
Final scores: 3/2/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Gable-end 9-over-9 window bands are still absent (blank ends) and roof mass/pitch remains overstated vs photo
footprintProblem: wrong-shape
