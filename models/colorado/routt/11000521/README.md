---
nrhp_ref: 11000521
name: Solandt Memorial Hospital
state: colorado
county: routt
city: Hayden
address: 150 W. Jackson St.
gers_id: bc479906-017a-4f89-be42-cc933c49bdcb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.2569565
lat: 40.49343455
eave_height_m: 8.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000521.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000521.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000521
sculpt: sculpt.py
anchor:
  lon: -107.2569565
  lat: 40.49343455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000EEEA556474D05AC068F5C429293F444089F7D2CA73D05AC0C993A46B263F44406214048F6FD05AC003024290283F4440C707872870D05AC0A263624E2B3F4440EEEA556474D05AC068F5C429293F4440
  bbox:
  - -107.257104
  - 40.49336
  - -107.256809
  - 40.4935091
publishable: false
footprint_problem: oversize
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000521 — Solandt Memorial Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; figures in Text PDF viewed, Photos PDF not digitized)

Section 7 + Figures 3-4 in Text PDF viewed (Photos PDF placeholder/not digitized): 1923 two-story blond brick hospital 64x32ft flat roof raised basement, red brick trim/sills/belt courses/parapet designs, symmetrical seven-bay north facade central entry paired windows flanking, single outer, concrete stairs/porch, 1-over-1 wood windows.

## Match decision

assumptive nearest: score16.8 dist23.2m (<=25m), 226m2/23.1x9.8m vs documented 190m2 19.5x9.8m — depth exact, length oversize; no other candidate within 250m. Flagged assumptive, road/address convergence from Jackson St siting.
Chosen GERS `bc479906-017a-4f89-be42-cc933c49bdcb` v4, score 16.8, dist 23.2 m,
area 226 m², margin 16.8, sources Microsoft ML Buildings, Overture height 5.541608810424805, name None, evidence ['dist 23.2m'].
Anchor = footprint ring vertex-mean (-107.2569565, 40.49343455), never the NRHP point [-107.25687628699995, 40.49318797900003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.1×9.8 m block (u at 18.3°, front +v), flat roof, 2 stories.
2. Openings/features: 7 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 8.6 m / total 9.3 m — two stories + raised basement/photo; Overture 5.54m too low for form, not used.
Gaps/inference: raised basement shown as foundation band; entry porch simplified. Mapillary not used.

## Judge reviews

# Independent judge — 11000521 Solandt Memorial Hospital (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text-only — Photos PDF not digitized, figures in Text PDF per README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/2.5/3.5/3 = 3.10
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: seven-bay symmetry only partly reads; raised basement, central entry porch/stairs and red-brick trim/belt courses weak against text description
footprintProblem: oversize — length oversize vs documented 64x32ft, assumptive match
