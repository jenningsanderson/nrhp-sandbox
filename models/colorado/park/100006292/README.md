---
nrhp_ref: 100006292
name: Spring House-Moynahan House
state: colorado
county: park
city: Alma
address: 53 South Pine St.
gers_id: 42ae2d20-6b94-4923-8b61-8ac36b7b2606
overture_version: 2
status: held
held_reason: below judge pass bar (mean 1.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.06205836666668
lat: 39.282223316666666
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006292.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006292.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006292
sculpt: sculpt.py
anchor:
  lon: -106.06205836666668
  lat: 39.282223316666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000028C6E86FF8835AC0E2E1E24D23A4434062A7B3EEFA835AC0D26EF4311FA44340EB1A2D07FA835AC01A97BBE01DA44340875858CBF8835AC0FCD3FCE71FA443400494E1D3F7835AC091C71D801EA443402F75EB90F6835AC02B3EF49320A4434028C6E86FF8835AC0E2E1E24D23A44340
  bbox:
  - -106.0621907
  - 39.2821618
  - -106.0619242
  - 39.2823274
publishable: false
footprint_problem: unverified-identity
quality:
  verdict: HELD
  score: 1.7
  scores_massing_openings_features_materials_footprint:
  - 1.5
  - 1.5
  - 1.0
  - 1.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 1.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006292 — Spring House-Moynahan House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (none digitized (both PDFs placeholder))

NO digitized evidence: Text PDF placeholder, Photos PDF placeholder. Form inferred only: main house footprint candidate 192m2/19.2x13.5m height 4.3m, Alma mining-town house assumed two-story gable frame — NOT documented. Small 20m2 candidate is spring house.

## Match decision

explicit: spring-house candidate0 20m2 score34 rejected as ancillary; main house candidate1 score33 dist7m chosen size convergence flagged.
Chosen GERS `42ae2d20-6b94-4923-8b61-8ac36b7b2606` v2, score 33.4, dist 6.6 m,
area 192 m², margin 0.0, sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.253467082977295, name None, evidence ['dist 6.6m'].
Anchor = footprint ring vertex-mean (-106.06205836666668, 39.282223316666666), never the NRHP point [-106.06203130799997, 39.28212614800003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.2×13.5 m block (u at 46.6°, front +v), gable_u roof, 2 stories.
2. Openings/features: 4 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.2 m / total 9.0 m — candidate height 4.3m below assumed eave; inferred.
Gaps/inference: ALL form inferred unverified placeholder-grade. Mapillary not used.

## Judge reviews

# Independent judge — 100006292 Spring House-Moynahan House (park County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (not-digitized — Text and Photos PDFs both placeholder); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 1.5/1.5/1/1.5/3 = 1.70
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: no digitized evidence: two-story gable frame house form, bays and materials are inferred placeholder, not documented
footprintProblem: unverified-identity — inferred main-house candidate, spring house separate
