---
nrhp_ref: 80000916
name: Townsend, Thomas B., House
state: colorado
county: montrose
city: Montrose
address: 222 S. 5th St.
gers_id: 8583a91a-43f2-40b7-8a13-87ac0dd7ea5a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.87348987499999
lat: 38.4744709
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000916.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000916.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000916
sculpt: sculpt.py
anchor:
  lon: -107.87348987499999
  lat: 38.4744709
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000D643EA2CE9F75AC0CF3758EEBB3C4340B3452D28E7F75AC04E379A6DB83C4340D24D0757E5F75AC0892F6EFEBA3C4340BFAB2F5CE7F75AC00A302C7FBE3C4340D643EA2CE9F75AC0CF3758EEBB3C4340
  bbox:
  - -107.8736069
  - 38.4743783
  - -107.8733728
  - 38.4745635
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000916 — Townsend, Thomas B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: c.1888 American Victorian two-story house steep cross gables dormers bay windows, front porch turned posts, stained glass doors, decorative shingles, chimneys.

## Match decision

score37 dist3m margin10; 208m2.
Chosen GERS `8583a91a-43f2-40b7-8a13-87ac0dd7ea5a` v4, score 36.7, dist 3.3 m,
area 208 m², margin 9.9, sources Microsoft ML Buildings, Overture height 6.007416248321533, name None, evidence ['dist 3.3m'].
Anchor = footprint ring vertex-mean (-107.87348987499999, 38.4744709), never the NRHP point [-107.87364056599995, 38.474498579000056].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.1×13.0 m block (u at -47.7°, front +v), gable_u roof, 2 stories.
2. Openings/features: 3 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.8 m / total 10.4 m — Overture 6.01m ~eave; ridge form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 80000916 Townsend, Thomas B., House (montrose County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/4 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: steep cross gables/dormers/bay windows simplified, front porch with turned posts displaced to side token; decorative shingles absent
footprintProblem: none
