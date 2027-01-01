---
nrhp_ref: 86000188
name: US Post Office--Trinidad Main
state: colorado
county: las-animas
city: Trinidad
address: 301 E. Main St.
gers_id: dabd1f91-f7c2-4560-8c82-4c3455a5091b
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.5031030625
lat: 37.1697813125
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000188.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000188.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000188
sculpt: sculpt.py
anchor:
  lon: -104.5031030625
  lat: 37.1697813125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003938222933205AC063BDACE4BE9542404F57772C36205AC0FF2B8606BD954240F19C2D2034205AC07ADC5CA1B49542401C284B0831205AC097A7188CB6954240AB80D65732205AC0E77926EABB9542408DE0905731205AC0C9EAB188BC954240874ECFBB31205AC0AB9DBC23BE95424099E436D032205AC07B33C577BD9542403938222933205AC063BDACE4BE954240
  bbox:
  - -104.5033065
  - 37.1695749
  - -104.5029927
  - 37.1698881
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000188 — US Post Office--Trinidad Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: Beaux-Arts one-story full basement brick post office metal hipped roof, massive Ionic portico four smooth columns pediment bullseye dentils, arched windows brick arches oversized keystones, granite foundation/steps, pilasters.

## Match decision

assumptive nearest score32 dist8m name Trinidad Post Office 580m2; flagged <34 name convergence.
Chosen GERS `dabd1f91-f7c2-4560-8c82-4c3455a5091b` v3, score 32.5, dist 7.5 m,
area 580 m², margin 13.6, sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.862663269042969, name 'Trinidad Post Office', evidence ['dist 7.5m'].
Anchor = footprint ring vertex-mean (-104.5031030625, 37.1697813125), never the NRHP point [-104.50290913299995, 37.16962584400005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.5×23.8 m block (u at -68.6°, front +v), hip roof, 1 story.
2. Openings/features: 3 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.2 m / total 8.8 m — Overture 5.86m ~eave; hip total form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 86000188 US Post Office--Trinidad Main (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/2.5/2/3.5/3.5 = 2.90
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: massive Ionic portico with pediment reduced to side token; arched windows with oversized keystones tiny under dominant hip roof
footprintProblem: none — assumptive name match
