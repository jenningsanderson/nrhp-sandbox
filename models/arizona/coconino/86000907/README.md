---
nrhp_ref: '86000907'
name: Our Lady of Guadaloupe Church
state: arizona
county: coconino
city: Flagstaff
address: 302 S. Kendrick
gers_id: 0d5ba1f4-9b02-4692-837e-bf28bf1ef2cc
overture_version: 3
status: finished
held_reason: null
lon: -111.653396425
lat: 35.1955878
eave_height_m: 6.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000907.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000907.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000907
sculpt: sculpt.py
anchor:
  lon: -111.653396425
  lat: 35.1955878
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fff22444d4e95bc0078a69f00899414037d60ffbcee95bc015a0b7c20599414049168b3acee95bc019f55a1a0999414046d33483d3e95bc00cdf0c480c994140fff22444d4e95bc0078a69f008994140
  bbox:
  - -111.6535807
  - 35.1954883
  - -111.6532122
  - 35.1956873
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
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

# 86000907 — Our Lady of Guadaloupe Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text not digitized; Photos PDF = inventory form + photo viewed: Our Lady of Guadalupe Church 1926, Gothic, 2 stories, 100x35 ft, coursed malpais rubble/stone walls, stone foundation, gable roof wood shingles, exposed rafters, pointed-arched leaded-glass windows, central double wood doors with strap hinges, CMU addition at rear. Photo: steep front gable, square bell tower at front-left with pyramidal cap and cross, round window in gable, pointed-arch windows along nave, cross on gable apex.

## Match decision

Chosen GERS `0d5ba1f4-9b02-4692-837e-bf28bf1ef2cc` v3, score 61.9, dist 3.1 m,
area 375.7 m², margin 23.9 over next candidate, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.653396425, 35.1955878), never the NRHP point (-111.65341946699999, 35.19550663200005).
Identity/held flags: awaiting independent judge; text not digitized, inventory-form evidence; rear CMU addition simplified

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.0×29.0 m modelled block centred
   (OU,OV)=(0.0,0.0) in footprint frame, front (+v) azimuth 90°,
   roof form per evidence (cross-gable kept legible where documented).
2. Openings/features: bay rhythm, doors/windows on modelled walls only
   (never bbox), porches attached to modelled front wall.
3. Refinement: documented bands/brackets/chimneys/dormers/signage only;
   no unevidenced chimneys/dormers; lettering not modelled.

Heights eave 6.4 m / total 10.6 m from documented stories/form
and photo proportion. Wall/roof/accent palette and stone texture from
evidence materials (not generic tan). Gaps/inference flagged in held_reason;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 86000907 (az6-1, separate critical judge, never sculptor)

Scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: rear CMU addition omitted/simplified and tower cross reaches 14.6 m vs stated total height 10.6 m in front matter, though the tall front-left tower matches the inventory photo silhouette
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py. Renderer is tan/texture-blind; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Inventory form+photo: coursed malpais stone Gothic church, steep front gable, square bell tower with pyramidal cap and crosses, round gable window, pointed-arch nave windows, central double doors. Model captures all of these legibly in render; footprint 375.7 m2 vs documented 100x35 ft (325 m2) plausibly includes rear addition, modelled block 319 m2.

Regression/detail check: Pointed-arch rhythm regular both nave sides; silhouette detail check passes — crosses on gable and tower (not spire/finial confusion), round window present, exposed-rafter brackets attempted, no invented dormers.
