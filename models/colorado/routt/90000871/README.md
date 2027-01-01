---
nrhp_ref: 90000871
name: Bell Mercantile
state: colorado
county: routt
city: Oak Creek
address: 101--111 Moffat Ave.
gers_id: 11251155-82be-47fa-9ef2-8013a9061873
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.956712525
lat: 40.27564065
eave_height_m: 6.4
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000871.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000871.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000871
sculpt: sculpt.py
anchor:
  lon: -106.956712525
  lat: 40.27564065
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000054F4D1F338BD5AC04B53A97E4A23444011C8258E3CBD5AC0FE874F954A234440FFA14F9A3CBD5AC071DF0FE4452344400D2E670039BD5AC0BFAA69CD4523444054F4D1F338BD5AC04B53A97E4A234440
  bbox:
  - -106.9568239
  - 40.2755677
  - -106.9566011
  - 40.2757136
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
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

# 90000871 — Bell Mercantile

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed (side with advertising signs): 1910 two-story frame general store, original shiplap siding, concrete beam foundation, rectangular plan, flat roof slanting to rear, front roof projection over storefront, two brick chimneys, recessed front entrance, multipaned storefront windows, smaller doctor-office storefront + second-floor entrance right.

## Match decision

score90 point-in-footprint margin61.1; 297m2/18.7x15.8m.
Chosen GERS `11251155-82be-47fa-9ef2-8013a9061873` v4, score 90.0, dist 0.0 m,
area 297 m², margin 61.1, sources Microsoft ML Buildings, Overture height 4.497371196746826, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-106.956712525, 40.27564065), never the NRHP point [-106.95660522099996, 40.275655002000065].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.7×15.8 m block (u at -0.9°, front +v), shed roof, 2 stories.
2. Openings/features: 4 front/back bays, 5 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.4 m / total 7.1 m — Overture 4.50m below two-story form; eave 6.4 shed total 7.1.
Gaps/inference: advertising signs/lettering not modelled; storefront projection as canopy. Mapillary not used.

## Judge reviews

# Independent judge — 90000871 Bell Mercantile (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/2.5/3.5/4 = 3.30
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: recessed storefront, doctor-office storefront and front roof projection weak; shed roof/chimneys/massing match but facade reads generic, signage absent
footprintProblem: none
