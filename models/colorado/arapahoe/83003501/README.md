---
nrhp_ref: 83003501
name: Seventeen Mile House
state: colorado
county: arapahoe
city: Parker
address: 8181 S. Parker Rd.
gers_id: 889ce0b4-b83a-406c-84e9-2d6f5fa68ee5
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.78763599999999
lat: 39.567973325
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003501.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003501.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003501
sculpt: sculpt.py
anchor:
  lon: -104.78763599999999
  lat: 39.567973325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001E520C9068325AC004CCD7C0B1C84340FA08FCE167325AC040129B34B2C843405F419AB168325AC0327216F6B4C84340838AAA5F69325AC0BB6FC67AB4C843401E520C9068325AC004CCD7C0B1C84340
  bbox:
  - -104.7876815
  - 39.5679246
  - -104.7875905
  - 39.5680225
publishable: false
footprint_problem: partial
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003501 — Seventeen Mile House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 distant viewed: squared-log one-story house enlarged to 1.5 story front covered clapboard, L addition NW, early front porch, oriented NE Parker Rd; adjoining pegged-beam barn NOT modelled.

## Match decision

score120 point-in+address but footprint only 40m2/10.2x3.9m — partial house wing; 355m2 candidate 12m likely barn+house merged rejected for house-only model. Flagged partial.
Chosen GERS `889ce0b4-b83a-406c-84e9-2d6f5fa68ee5` v1, score 120.0, dist 0.0 m,
area 40 m², margin 59.0, sources OpenStreetMap, Overture height None, name None, evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00'].
Anchor = footprint ring vertex-mean (-104.78763599999999, 39.567973325), never the NRHP point [-104.78764208993192, 39.56799070842172].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.2×3.9 m block (u at -65.4°, front +v), gable_u roof, 1 story.
2. Openings/features: 3 front/back bays, 1 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.2 m / total 5.4 m — 1.5-story form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 83003501 Seventeen Mile House (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/3/2.5/3.5/2 = 2.70
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: L-plan 1.5-story log/clapboard house reduced to narrow gable slice with oversized porch; NW addition and full house massing absent
footprintProblem: partial — footprint is only a 40m2 wing of house
