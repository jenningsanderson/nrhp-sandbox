---
nrhp_ref: 85002565
name: Smith, William, House
state: colorado
county: arapahoe
city: Aurora
address: 412 Oswego Ct.
gers_id: 7dbd1069-812a-4447-987f-9fbc0e9f7744
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.84989181
lat: 39.72146825
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002565.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002565.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002565
sculpt: sculpt.py
anchor:
  lon: -104.84989181
  lat: 39.72146825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000B000000BC17A94162365AC0800D881057DC43405C51EF4E63365AC0C6B3154559DC43406EBF7CB262365AC0085BECF659DC4340081F4AB464365AC05FC2572A5EDC43401F16C50666365AC083424EA95CDC43403211251065365AC0CC84BAA35ADC4340E3C9C91F67365AC085B01A4B58DC434049AC7B1A66365AC075C12A2856DC43402CF52C0865365AC0BB25396057DC434044DE72F563365AC05105ED1F55DC4340BC17A94162365AC0800D881057DC4340
  bbox:
  - -104.8500442
  - 39.7213478
  - -104.8497471
  - 39.7216237
publishable: false
footprint_problem: oversize
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002565 — Smith, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: 1910 Foursquare square plan hipped roof broad bracketed eaves, two-story side bay, hipped porch square posts pedimented entrance fishscale shingles, 1/1 sash stone sills brick belt, stained glass, two external brick chimneys, rear addition.

## Match decision

score39 dist1m margin4; 376m2 oversize incl porch/addition flagged.
Chosen GERS `7dbd1069-812a-4447-987f-9fbc0e9f7744` v2, score 39.4, dist 0.6 m,
area 376 m², margin 4.4, sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.813138008117676, name None, evidence ['dist 0.6m'].
Anchor = footprint ring vertex-mean (-104.84989181, 39.72146825), never the NRHP point [-104.85002005499996, 39.72141056700008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.9×21.9 m block (u at -53.5°, front +v), hip roof, 2 stories.
2. Openings/features: 3 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.8 m / total 9.8 m — Overture 4.81m below eave; form-based.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 85002565 Smith, William, House (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/3/2.5/3.5/2.5 = 2.80
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: square Foursquare stretched oversize; hipped pedimented porch is side token, two-story side bay and fishscale/bracket detail absent
footprintProblem: oversize — 376m2 incl porch/addition
