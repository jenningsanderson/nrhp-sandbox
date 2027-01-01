---
nrhp_ref: 05000783
name: First Methodist Episcopal Church
state: colorado
county: las-animas
city: Trinidad
address: 216 Broom St.
gers_id: 4ab9a542-5f6a-4437-9932-169f39ae9e06
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.51115335882353
lat: 37.17354065294118
eave_height_m: 7.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000783.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000783.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000783
sculpt: sculpt.py
anchor:
  lon: -104.51115335882353
  lat: 37.17354065294118
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000120000006E313F37B4205AC00520A45D3B9642405B892FC9B7205AC0EEDDD5613B96424025E99AC9B7205AC006B0123D3A964240A826778EB7205AC006B0123D3A9642407286E28EB7205AC00097B66E39964240A2AE5A3EB7205AC0A8F5C83038964240AE2B6684B7205AC05559CAE8369642400D4BA885B7205AC020BCD12236964240313894EBB7205AC04A3B7F24369642402517ADEDB7205AC0388E0EFE349642405B5B1DA5B7205AC0A3CE37FD349642404F3A36A7B7205AC0BC4450903396424002A08A1BB7205AC0753C66A0329642407AC2B755B5205AC0753C66A032964240BBCBEAC2B4205AC098CA918433964240F16B7FC2B4205AC05CACA8C1349642402D70C339B4205AC0C7ECD1C0349642406E313F37B4205AC00520A45D3B964240
  bbox:
  - -104.5112261
  - 37.17342
  - -104.5109995
  - 37.1736872
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000783 — First Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: Romanesque Revival buff brick irregular plan two stories raised basement, central metal dome complex roof, three short square crenellated corner towers limestone trim/belt/dripstone/coping, arched tower entrances, sandstone foundation.

## Match decision

score108 point-in+name margin96; 513m2.
Chosen GERS `4ab9a542-5f6a-4437-9932-169f39ae9e06` v2, score 108.0, dist 0.0 m,
area 513 m², margin 96.3, sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.193804740905762, name 'First United Methodist Church', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.72 'First United Methodist Church'"].
Anchor = footprint ring vertex-mean (-104.51115335882353, 37.17354065294118), never the NRHP point [-104.51110592199996, 37.17362618800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.5×20.0 m block (u at 89.9°, front +v), hip roof, 2 stories.
2. Openings/features: 5 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 7.2 m / total 10.0 m — Overture 5.19m below eave; dome/towers form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 05000783 First Methodist Episcopal Church (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/3/3.5/4 = 3.30
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: central metal dome is a wireframe token sunk in hip roof; three crenellated corner towers present but arched entrances/limestone trim weak
footprintProblem: none
