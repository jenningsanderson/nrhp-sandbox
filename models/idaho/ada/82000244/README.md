---
nrhp_ref: '82000244'
name: St. Alphonsus' Hospital Nurses' Home and Heating Plant/Laundry
state: idaho
county: ada
city: Boise
address: N. 4th St. between Washington and State Sts.
gers_id: c5ecc6f3-6af5-4036-b72e-bda539d92320
overture_version: 2
status: finished
held_reason: null
lon: -116.19504225
lat: 43.6166645375
eave_height_m: 14.6
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000244
sculpt: sculpt.py
anchor:
  lon: -116.19504225
  lat: 43.6166645375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000025fcf7857c0c5dc02f8f90dcf5ce4540b8acc266800c5dc0b6d37bcfedce4540447463d57b0c5dc0b2e03433e9ce4540801f1f3e7a0c5dc0bd3ac780ecce4540b488cd6c7c0c5dc06e217eb4eece4540a99894cc7b0c5dc0a97bae00f0ce45407a1dcc81790c5dc0332372b0edce4540b7b17ed8770c5dc0d26aed22f1ce454025fcf7857c0c5dc02f8f90dcf5ce4540
  bbox:
  - -116.195337
  - 43.6164917
  - -116.1948148
  - 43.6168781
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000244 — St. Alphonsus' Hospital Nurses' Home and Heating Plant/Laundry

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

red brick nurses' home four stories tall on a tall stone basement, 88ft8in-by-106ft2in minimally U-shaped plan, light well from east, outset one-story porch with square brick columns, paired double-hung sash, denticulated iron cornice, smooth-coped parapet; heating plant one-story, four bays wide on State, nine deep along Fourth, tall battered corbel-topped brick smokestack at northeast corner, tall multi-light shop windows. Photos: Building A view from north, Building B view from southwest.

## Match decision

Point-in nurses' home c5ecc6f3 v2 score90 dist0 area846m2 (33.4x28.0m vs documented 32.3x27.0m, U-notch/light-well in outline); heating plant bdeb79ec area447m2 33.0x13.8m named Idaho Division of Public Works at 4th/State, rejected as anchor but modelled as second building. Hence one-of-several. Extant: both in state use (Commission for the Blind / Division of Public Works), photo 2019.
Anchor = footprint ring vertex-mean (-116.19504225, 43.6166645375), never the NRHP point
(-116.19515823299997, 43.61666447500005).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 54.9 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 14.6 m / total 19.5 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.54, 0.3, 0.22, 1], roof [0.36, 0.34, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Bay counts from photo proportion; smokestack height estimated; rear elevations simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000244 St. Alphonsus' Hospital Nurses' Home and Heating Plant/Laundry (stage-3)
Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Paired sash and outset porch are largely lost in sparse single windows and blank brick walls; heating-plant stack reads short/thick at block scale.
footprintProblem: one-of-several
Evidence: NPS/photo: four-story red-brick nurses' home on tall stone basement, 88'8"x106'2" minimally U plan/light well, outset porch square brick columns, paired sash, denticulated cornice/parapet; one-story heating plant 4x9 bays, tall battered corbel-topped stack, multi-light shop windows. Render: both buildings, U notch, brick texture (mean 0.51/0.29/0.21, factor white) and stack present, but fenestration sparse/unpaired, porch/cornice token, basement plain band. One-of-several not a cap. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: outset porch and denticulated cornice remain token and the tall stone basement reads as a plain cream band
footprintProblem: one-of-several
Candidate verified identical to rounds/stage-5.gltf and rendered z-buffered with sampled wall texture (mean [0.52,0.29,0.21]) at az45/225 against NPS photos/text. Four-storey U-plan nurses' home with paired sash rows and the one-storey heating plant with tall stack and multi-light shop windows both read clearly; one-of-several is not a cap.
