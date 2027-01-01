---
nrhp_ref: 98000294
name: Foster--Buell Estate
state: colorado
county: arapahoe
city: Cherry Hills Village
address: 2700 E. Hampden Ave.
gers_id: 825f06bb-0671-4bc9-a1d6-54c484ce8e34
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.95076968205127
lat: 39.64726914102564
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000294
sculpt: sculpt.py
anchor:
  lon: -104.95076968205127
  lat: 39.64726914102564
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000028000000BAE81A1CDB3C5AC09F15623FD5D243400D7448C5DA3C5AC0C8940F41D5D24340C063D3A5DA3C5AC05D54E641D5D24340B4FDD071DA3C5AC087D39343D5D24340B4A1AC29DA3C5AC01C936A44D5D243407F01182ADA3C5AC057AB1B94D5D24340E4E02DEBD93C5AC0812AC995D5D243405B423EE8D93C5AC052088959D4D243400EEDAD92D93C5AC07C87365BD4D243401A0E9590D93C5AC01133A083D3D24340CDBBA074D83C5AC023707F89D3D24340F63A4E76D83C5AC07C87365BD4D24340BB0B9414D83C5AC0A506E45CD4D2434038899C19D83C5AC0ECAC7191D6D243405CBE3FEFD73C5AC0806C4892D6D24340261EABEFD73C5AC0B623E6A3D6D24340E55C2FF2D73C5AC0CDD545C0D7D24340E55C2FF2D73C5AC0B59377C4D7D243409175DD00D83C5AC0B59377C4D7D24340AFD3A304D83C5AC002B5BD82D9D24340CD316A08D83C5AC00DE7751FDBD24340B5EF9B0CD83C5AC083B57B03DDD243409DADCD10D83C5AC03B17EBC0DED24340F1AB2814D83C5AC0C398993EE0D24340503E986FD83C5AC09919EC3CE0D2434079BD4571D83C5AC02EED2F16E1D24340373E4970D93C5AC0B16F2711E1D243400EBF9B6ED93C5AC09314FD46E0D243403DCD6ED2D93C5AC06A954F45E0D24340C04F66CDD93C5AC02F27B220DED24340C0DC3873D93C5AC059A65F22DED24340029EB470D93C5AC030B72000DDD24340432E8210DA3C5AC0DCB8C5FCDCD243408A0BF615DA3C5AC04002356BDFD2434054ADE012DB3C5AC0C3842C66DFD243400DD06C0DDB3C5AC047F9EEFBDCD243403C968801DC3C5AC0CA7BE6F6DCD243404EBC5EF5DB3C5AC00964C0A3D7D2434001C68E21DB3C5AC0F121F2A7D7D24340BAE81A1CDB3C5AC09F15623FD5D24340
  bbox:
  - -104.9509281
  - 39.6470799
  - -104.9506796
  - 39.6474941
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000294 — Foster--Buell Estate

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: symmetrical 2.5-story gable brown brick Colonial Revival, central block double wings intersecting gables enclosed porch, one-story wings/sunrooms, two-story west porch, dormers, chimneys.

## Match decision

score90 point-in margin82; 701m2.
Chosen GERS `825f06bb-0671-4bc9-a1d6-54c484ce8e34` v1, score 90.0, dist 0.0 m,
area 701 m², margin 81.8, sources OpenStreetMap, Overture height 12.0, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-104.95076968205127, 39.64726914102564), never the NRHP point [-104.95076881799997, 39.64734157600003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 45.7×21.0 m block (u at -89.2°, front +v), gable_u roof, 2 stories.
2. Openings/features: 7 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 7.0 m / total 10.4 m — Overture 12m peak/chimney; form eave/total.
Gaps/inference: wings simplified rectangle. Mapillary not used.

## Judge reviews

# Independent judge — 98000294 Foster--Buell Estate (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/3/2.5/3.5/3.5 = 3.00
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: symmetrical central block/double wings/intersecting gables flattened to long gable rectangle; dormers and enclosed porch token-sized
footprintProblem: none
