---
nrhp_ref: 95001149
name: Alamosa County Courthouse
state: colorado
county: alamosa
city: Alamosa
address: 702 Fourth St.
gers_id: 235a7bf8-498b-44ac-b18d-13c3551a4b99
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.86759783636363
lat: 37.46892317727273
eave_height_m: 7.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001149
sculpt: sculpt.py
anchor:
  lon: -105.86759783636363
  lat: 37.46892317727273
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000a2adef6888775ac02f1114e40cbc4240f574649b8a775ac06bcda0eb0cbc4240fb905ca38a775ac0b0647db905bc42405a400d8489775ac05c6622b605bc4240efffe38489775ac0e002bffc04bc42401e392dd38a775ac0c8c0f00005bc424048b8dad48a775ac0ab7f6b8203bc42402a9f2f078b775ac0403f428303bc4240e8ddb3098b775ac0948b8c6901bc42409613a39d89775ac0accd5a6501bc4240f532e59e89775ac006bd378600bc4240ff0d356582775ac0bec8ba6e00bc4240e1af6e6182775ac075f6df9403bc4240d5eaabab82775ac09f758d9603bc4240e10b93a982775ac057a9ea2f05bc4240ab3a504c83775ac08028983105bc4240167b794b83775ac05c6622b605bc4240d0752b9581775ac04a2943b005bc42406a3af18b81775ac03b1bf2cf0cbc42406f641ef983775ac00b9755d80cbc42400a40ed0184775ac0e5773f1306bc42403d89be7188775ac05cf0582206bc4240a2adef6888775ac02f1114e40cbc4240
  bbox:
  - -105.8678612
  - 37.4687632
  - -105.8672819
  - 37.4691443
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001149 — Alamosa County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; U-plan rectangle. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

U-shaped two-story courthouse complex 3 units covered walkways + jail SW, 19500 sq ft concrete foundation brick walls clay tile roofs, 6/6 sash concrete sills, central gabled/curvilinear parapets Palladian brickwork, arcades, entry porch front gable tile roof arched openings. Photo 1 viewed: U complex twin gabled ends arcade.

## Match decision

Chosen GERS `235a7bf8-498b-44ac-b18d-13c3551a4b99` v1, score 115.0, dist 0.0 m,
area 1396.9 m², name Alamosa County Courthouse, sources ['OpenStreetMap']. point-in+name score115.
Anchor = footprint ring vertex-mean (-105.86759783636363, 37.46892317727273), never the NRHP point [-105.86770468099996, 37.468817743000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.2×33.9 m block on footprint axes (u at 179.5°,
   front at +v), gable_u roof, eave 7.6 m / total 9.0 m.
2. Openings/features: 9 front bays, 2 floor(s), features: parapet arch porch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.45, 0.22, 0.18, 1] roof [0.62, 0.36, 0.28, 1],
   texture brick/clay tile. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 95001149 Alamosa County Courthouse

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/3/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: U-shaped complex with twin curvilinear/gabled ends, arcades, covered walkways and courtyard flattened into one rectangular slab under a huge red pyramid roof; entry porch is a small canopy fragment.
footprintProblem: complex footprint rectangle; U-plan simplified
