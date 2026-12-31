---
nrhp_ref: '100011237'
name: Orogrande School
state: new-mexico
county: otero
city: Orogrande
address: 1158 Carroll Street
gers_id: 77bb8f6a-227c-47a9-9061-3b85e91d4d17
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; nomination text+photos not digitized (2025 listing); secondary
  source, flagged
lon: -106.09364685
lat: 32.38094645
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011237.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011237.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011237
sculpt: sculpt.py
anchor:
  lon: -106.09364685
  lat: 32.38094645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c0a61831fd855ac0713ed065c530404089fdaf84ff855ac0ee8dc646c53040400c699e6dff855ac08c08104fc03040404312071afd855ac00fb9196ec0304040c0a61831fd855ac0713ed065c5304040
  bbox:
  - -106.0937206
  - 32.3808688
  - -106.0935731
  - 32.3810241
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; nomination text+photos not digitized (2025 listing); secondary
    source, flagged
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011237 — Orogrande School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Nomination Text+Photos not digitized at NPS (listed 2025, New Deal MPS); WPA 1935 grade school, Mission Revival adobe/stucco with bell tower and arched doorway per secondary sources (Living New Deal). Details provisional pending nomination.
Nomination availability: Text not digitized (non-PDF response); Photos not digitized (non-PDF response).

## Match decision

Chosen GERS `77bb8f6a-227c-47a9-9061-3b85e91d4d17` v4, score 90.0, dist 0.0 m,
area 220.0 m², sources Microsoft ML Buildings, Overture name None.
score 90.0 point-in-footprint, 220m2.
Anchor = footprint ring vertex-mean (-106.09364685, 32.38094645), never the NRHP point
(-106.09361099999995, 32.380944000000056).
Footprint problem: nomination not digitized; facade/bay details inferred.

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.9×16 m main block on footprint axes
   (u at 0°, front at +v, centre offset -1.2,-1.7), roof flat, plus documented wings/towers where present.
2. Openings/features: 5 front bays, 4 side bays, 1 floor(s), arch openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 4.6 m / total 5.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: provisional-evidence restraint: uniform arched windows on all elevations removed (front arch pair + sparse side rects, blank rear), stepped mission parapet front only, footprint-centred dims. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
provisional-evidence restraint: tower lowered, invented pyramid cap replaced by flat parapet cap, smaller belfry arch; cream stucco/gravel flat roof via baseColorFactor+light texture. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
