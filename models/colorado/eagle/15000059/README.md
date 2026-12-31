---
nrhp_ref: 15000059
name: Notch Mountain Shelter
state: colorado
county: eagle
city: Minturn
address: Notch Mtn. Summit, White River NF
gers_id: 43f4ad87-68e6-4fdb-80d2-4f5364e01fc7
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.4592605
lat: 39.469507
eave_height_m: 3.0
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000059
sculpt: sculpt.py
anchor:
  lon: -106.4592605
  lat: 39.469507
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d36a48dc639d5ac028999cda19bc434049810530659d5ac028999cda19bc434049810530659d5ac012a5bdc117bc4340d36a48dc639d5ac012a5bdc117bc4340d36a48dc639d5ac028999cda19bc4340
  bbox:
  - -106.459301
  - 39.469475
  - -106.45922
  - 39.469539
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 1.5
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000059 — Notch Mountain Shelter

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text-only (Photos PDF not digitized).

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1933 one-story WPA Rustic stone shelter, rectangular 26x20ft at stone foundation, random ashlar local granite walls ~18in, single-pitch shed roof log frame/membrane (orig metal), parapet squared turrets NW/SW corners, only windows west side three fixed sashes 28x61in, entry door north side, awnings north+west log/cedar shingle, massive stone fireplace/chimney centered east wall tapering above roofline. Photos PDF not digitized (placeholder page viewed).

## Match decision

Chosen GERS `43f4ad87-68e6-4fdb-80d2-4f5364e01fc7` v1, score 62.7, dist 2.3 m,
area 50 m², sources OpenStreetMap. score62.7 name-sim1.00 dist2.3m sole candidate; footprint 7.1x7.0m vs text 7.9x6.1m close.
Anchor = footprint ring vertex-mean (-106.4592605, 39.469507), never the NRHP point
(-106.45925541099996, 39.469454033000034).

## Model / stages / palette / heights

1 massing stone block shed roof sloping to west front; 2 west triple window + north door; 3 corner turret parapets, east chimney, west/north awnings. Palette grey granite, dark roof, log brown.

Heights eave 3.0 m / total 3.9 m: Eave 3.0/total 3.9m inferred one-story shed section from text proportions; no Overture height.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 15000059 Notch Mountain Shelter (eagle, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 2.5/1.5/2.5/3.5/4 = 2.80
Verdict: HELD
Largest discrepancy: Text-only: shed roof is an overshooting slab, corner turrets and massive east chimney are crude, and west triple window/north door/awnings are not legible.
footprintProblem: none

Footprint name match, size close to 26x20ft. Granite palette plausible.
