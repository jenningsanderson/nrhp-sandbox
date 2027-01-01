---
nrhp_ref: 786690
name: Crissey, Herbert and Edith, House
state: colorado
county: mesa
city: Palisade
address: 218 W. 1st St.
gers_id: dc2f34b2-248c-4fca-8fc2-d4c5a6d789b0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.352523015
lat: 39.112465900000004
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000402.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000402.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000402
sculpt: sculpt.py
anchor:
  lon: -108.352523015
  lat: 39.112465900000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000EB6E9EEA90165BC0B5C766A2638E4340C80BE9F090165BC05D5AC3FB608E434016F71F998E165BC0A5202EEF608E434004BA40938E165BC0F155E185638E4340C3CAB2718E165BC05C960A85638E4340CFEB996F8E165BC002D53F88648E4340C9FDB38B8E165BC002D53F88648E434016E016878E165BC05485ABA8668E43403483F8C08E165BC0E94482A9668E4340D563B6BF8E165BC0B3452D28678E4340D44911748F165BC09C035F2C678E4340408A3A738F165BC0844BC79C678E4340F8640FFE8F165BC0D74922A0678E4340578451FF8F165BC06047D224678E4340098849B890165BC048050429678E434069A78BB990165BC0C0C5D4A7668E43406EF195E590165BC05485ABA8668E434057AFC7E990165BC032E312EC648E43402D5E2C0C91165BC0C6A2E9EC648E4340B6FC1B0F91165BC04A873DA3638E4340EB6E9EEA90165BC0B5C766A2638E4340
  bbox:
  - -108.3526037
  - 39.1123332
  - -108.3524436
  - 39.1125374
publishable: false
footprint_problem: oversize
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000402 — Crissey, Herbert and Edith, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: Classic Cottage weatherboard asphalt hip roof dormers, cobblestone chimneys concrete caps diamond-pane upper sash, one-story north extension half-hip triple casements, porch.

## Match decision

score34 dist6m margin8; 268m2 oversize incl extension flagged.
Chosen GERS `dc2f34b2-248c-4fca-8fc2-d4c5a6d789b0` v2, score 34.3, dist 5.7 m,
area 268 m², margin 8.4, sources OpenStreetMap, Microsoft ML Buildings, Overture height 6.268032550811768, name None, evidence ['dist 5.7m'].
Anchor = footprint ring vertex-mean (-108.352523015, 39.112465900000004), never the NRHP point [-108.35246532399998, 39.11228167000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.8×22.5 m block (u at -0.8°, front +v), hip roof, 1 story.
2. Openings/features: 3 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.8 m / total 6.8 m — Overture 6.27m ~ridge; form eave/total.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 03000402 Crissey, Herbert and Edith, House (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/2.5 = 2.90
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: hip cottage stretched long; dormers token, north half-hip extension and porch barely read, cobblestone chimneys present
footprintProblem: oversize
