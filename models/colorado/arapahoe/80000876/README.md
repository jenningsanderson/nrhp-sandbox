---
nrhp_ref: 80000876
name: Littleton Town Hall
state: colorado
county: arapahoe
city: Littleton
address: 2450 W. Main St.
gers_id: ef660b3e-65ba-4e1f-a721-42c88e9ad416
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.01675421875
lat: 39.61340426875
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000876.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000876.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000876
sculpt: sculpt.py
anchor:
  lon: -105.01675421875
  lat: 39.61340426875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000070BEC74F19415AC0894B44AE8ACE434064E2FB8719415AC06C4C3E2C8ACE43405EDD0C9219415AC0ECFBCB4983CE4340DC77561C18415AC06F7EC34483CE4340BE19901818415AC09E1095A185CE4340ADE2E88516415AC08CD3B59B85CE4340121E238F16415AC04DB450D77FCE4340C6A354C213415AC0BFF968CC7FCE43407FC6E0BC13415AC02EEB596B83CE43406A3D320C0E415AC0A535615683CE4340889BF80F0E415AC0002B76EA80CE4340B237E7960C415AC0EEED96E480CE43400536429A0C415AC08A004CBE7ECE43401E95511B0B415AC078C36CB87ECE43403CDC0E0D0B415AC0548039C489CE4340E234E95B0B415AC0DDED7A698ACE434070BEC74F19415AC0894B44AE8ACE4340
  bbox:
  - -105.0171857
  - 39.6132422
  - -105.0162995
  - 39.6136072
publishable: false
footprint_problem: oversize-merged
quality:
  verdict: HELD
  score: 2.1
  scores_massing_openings_features_materials_footprint:
  - 1.5
  - 2.0
  - 2.0
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000876 — Littleton Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 facade detail viewed: 1920 2.5-story rectangular town hall 50ft frontage, north facade architectural terra cotta Italianate ornament, arched windows, pointed lancet arcade ground floor (entrance/firehouse arches), roof tiles.

## Match decision

score90 point-in but footprint 2144m2/76x39m named Thomas House is merged downtown block, not 50ft-frontage hall alone — flagged merged/oversize, chosen as only point-in candidate.
Chosen GERS `ef660b3e-65ba-4e1f-a721-42c88e9ad416` v2, score 90.0, dist 0.0 m,
area 2144 m², margin 62.5, sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.937361717224121, name 'Thomas House', evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-105.01675421875, 39.61340426875), never the NRHP point [-105.01684790399997, 39.61338143300003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 76.0×39.4 m block (u at -0.7°, front +v), flat roof, 2 stories.
2. Openings/features: 3 front/back bays, 10 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 8.2 m / total 9.0 m — Overture 5.94m merged-block average, rejected; 2.5-story form eave 8.2.
Gaps/inference: model extents are whole merged block; lancet arcade as gothic windows front. Mapillary not used.

## Judge reviews

# Independent judge — 80000876 Littleton Town Hall (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 1.5/2/2/3.5/1.5 = 2.10
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: model is whole merged block as low slab; terra-cotta Italianate facade, lancet arcade and arched windows reduced to tiny marks on long wall
footprintProblem: oversize-merged — 2144m2 downtown block vs 50ft-frontage hall
