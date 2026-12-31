---
nrhp_ref: '85002171'
name: B. B. Moeur Activity Building
state: arizona
county: maricopa
city: Tempe
address: ASU Campus (Bldg. 37)
gers_id: 85e7d910-aa4f-43d2-8c65-08ea64322b71
overture_version: 2
status: finished
held_reason: null
lon: -111.93616585
lat: 33.41790432
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002171.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002171.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002171
sculpt: sculpt.py
anchor:
  lon: -111.93616585
  lat: 33.41790432
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000cb113290e7fb5bc0df3e613f7ab54040b4345c89e5fb5bc015f6fe507ab540406d6ef195e5fb5bc0f7b7ba5285b54040ef8bf09be7fb5bc07a3ab24d85b54040c50c439ae7fb5bc03af5375783b54040b0d12813edfb5bc03af5375783b54040b0d12813edfb5bc05dc5e23785b540406e94ab0eeffb5bc05dc5e23785b540406e94ab0eeffb5bc0d306712f7ab54040935c59fdecfb5bc00fc3fd367ab5404069ddabfbecfb5bc0bb4ed99f7ab54040c9192f82ebfb5bc068507e9c7ab540409f9a8180ebfb5bc01bb96e4a79b54040dc31d010e9fb5bc075bcb84379b540405393e00de9fb5bc08cca3ca87ab5404054b02193e7fb5bc0af44fbb37ab54040cb113290e7fb5bc0df3e613f7ab54040
  bbox:
  - -111.9364659
  - 33.4177632
  - -111.9358848
  - 33.4181312
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002171 — B. B. Moeur Activity Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1936-39 B.B. Moeur Activity Building: flat-roofed 1-story (over 25ft high) Federal Moderne, frontage 177ft depth 123ft, H-shaped wings extending ~20ft north/5ft south, concrete frame adobe infill, stucco scored horizontally, entry 4 pairs flush doors 9-light with 30-light transoms between Moderne pilasters with polychrome brickwork, similar pilasters other facades. Inventory form read.

## Match decision

Chosen GERS `85e7d910-aa4f-43d2-8c65-08ea64322b71` v2, score 107.1, dist 0.0 m,
area 1823.5 m², Overture height 6.447246074676514, name Moeur Building.
named Moeur Building candidate score 107 point-in; footprint 54x41m = 177x123ft approx. Anchor = footprint ring vertex-mean (-111.93616585, 33.41790432),
never the NRHP point [-111.93598624999998, 33.417807528000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°),
   modelled bbox within footprint; merged/oversize blocks shrunk to documented
   dimensions as noted above.
2. Openings/features: dense regular dark-glass strip-panels (sub-panels ≤1.1 m,
   trim backing) on modelled wall planes of each range only, storefronts,
   entries, porches/porticos/arcades as documented; no invented
   chimneys/dormers/signage (blank pale sign panels where documented).
3. Refinement: parapets/cornices/bands/pilasters; flat roofs pale inset behind
   parapets; accent near-black is dark glass only.

Heights eave 7.8 m / total 8.6 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.8, 0.7, 0.58, 1] ROOF [0.74, 0.7, 0.64, 1] TEXTURE stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Judge reviews

# Judge — 85002171 B. B. Moeur Activity Building (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: polychrome brickwork and 30-light transoms are simplified to plain pilasters and single transom lights
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Named footprint, H-plan wings projecting north, tall Moderne windows between pilasters, 4-pair entry and scored-stucco bands match inventory form; height over 25ft respected.

Palette/wall baseColorFactor check: wall baseColorFactor ABSENT in
candidate.gltf — wall colour is carried only by the embedded wall texture
(mean colour approx. the README WALL palette); roof/trim/accent
baseColorFactors are present as raw palette values. Sculptor brief predated
the encoding mandate, so absence is noted here and reflected in the
materials score, not treated as a separate geometry failure.

Regression/detail check: stage-3 candidate compared with rounds/stage-1/2
concept (massing -> openings -> materials); no complexity-without-evidence
regression found — windows remain regular in rhythm (no irregular overlapping
openings), and silhouette details (parapets, cornices, towers/caps, dormers,
sign panels without invented lettering, no invented chimneys/statues) were
checked against nomination text/photos. Renderer painter-sort triangulation
not counted as geometry.

Ship everything with quality noted; no fix round required by the pass bar.
