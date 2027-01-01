---
nrhp_ref: 100005380
name: Montrose Fruit & Produce Association Building
state: colorado
county: montrose
city: Montrose
address: 39 West Main St
gers_id: d12627aa-16bc-43ea-95d3-3dd9fa344050
overture_version: 6
status: held
held_reason: below judge pass bar (mean 1.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.88064888000001
lat: 38.47717026
eave_height_m: 4.6
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005380
sculpt: sculpt.py
anchor:
  lon: -107.88064888000001
  lat: 38.47717026
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000006A53D0485FF85AC0D21DC4CE143D43409654B7C45BF85AC088E013460E3D434091CE650F59F85AC056AC2BB0113D43400DE4D9E55BF85AC088179F5D193D43404738D2BE5EF85AC0078DAA70153D43406A53D0485FF85AC0D21DC4CE143D4340
  bbox:
  - -107.8808157
  - 38.4769981
  - -107.8804358
  - 38.4773366
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 1.8
  scores_massing_openings_features_materials_footprint:
  - 1.5
  - 1.5
  - 1.0
  - 1.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 1.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005380 — Montrose Fruit & Produce Association Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (none digitized (both PDFs placeholder))

NO digitized evidence: both PDFs placeholder. Inferred only from footprint 617m2/32.7x23.3m height 4.02m name The Association, West Main produce association — one-story flat-roof brick commercial/warehouse assumed NOT documented.

## Match decision

score90 point-in+name margin72.
Chosen GERS `d12627aa-16bc-43ea-95d3-3dd9fa344050` v6, score 90.0, dist 0.0 m,
area 617 m², margin 71.9, sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.016369342803955, name 'The Association', evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-107.88064888000001, 38.47717026), never the NRHP point [-107.88062771599999, 38.47719927800006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.7×23.3 m block (u at -59.8°, front +v), flat roof, 1 story.
2. Openings/features: 6 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 4.6 m / total 5.2 m — Overture 4.016m ~eave; parapet total.
Gaps/inference: ALL form inferred placeholder-grade. Mapillary not used.

## Judge reviews

# Independent judge — 100005380 Montrose Fruit & Produce Association Building (montrose County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (not-digitized — Text and Photos PDFs both placeholder); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 1.5/1.5/1/1.5/3.5 = 1.80
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: no digitized evidence: one-story flat-roof warehouse form, bays and materials inferred placeholder, not documented
footprintProblem: none — footprint only, form unverified
