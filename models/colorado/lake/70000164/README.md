---
nrhp_ref: 70000164
name: Healy House
state: colorado
county: lake
city: Leadville
address: 912 Harrison Ave.
gers_id: c36baca0-5e9f-44ab-9e91-ec479fff01a5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.28891111666667
lat: 39.25221186666666
eave_height_m: 9.3
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000164
sculpt: sculpt.py
anchor:
  lon: -106.28891111666667
  lat: 39.25221186666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005580947d7c925ac027350fbb4aa04340ee4ff39f7f925ac046b0164449a0434095664ef27e925ac0c4af58c345a0434055c5afb37c925ac053acbfca46a043408aef7a1f7d925ac09f573cf548a0434067614f3b7c925ac022646a5c49a043405580947d7c925ac027350fbb4aa04340
  bbox:
  - -106.2890396
  - 39.252129
  - -106.2888325
  - 39.2522806
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000164 — Healy House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1878 wood-frame house originally two stories nine rooms, third floor added 1898 (text also 1888 purchase), simple hipped roof, Victorian unpretentious exterior, two-story wooden porch plain square columns/pilasters cutwork balustrade dentil cornice scroll brackets, second balcony uncovered, east kitchen/barn additions ell south 1958 frame wood siding matching, shutters. Photo 1 viewed: three-story siding house, two-story porch left, bay window front, chimneys, lower east addition.

## Match decision

Chosen GERS `c36baca0-5e9f-44ab-9e91-ec479fff01a5` v2, score 90.0, dist 0.0 m,
area 177 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in dist0 margin73.5; footprint 17.2x12.4m includes additions/ell.
Anchor = footprint ring vertex-mean (-106.28891111666667, 39.25221186666666), never the NRHP point
(-106.28891657199995, 39.252203294000026).

## Model / stages / palette / heights

1 three-story hip-roof frame block + lower east ell; 2 regular windows, bay window, door; 3 two-story porch columns/balcony rail, chimneys, shutters implied trim. Palette weathered siding cream trim.

Heights eave 9.3 m / total 11.0 m: Eave 9.3/total 11.0m three stories hip inferred; Overture 3.89m rejected.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 70000164 Healy House (lake, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3.5/3/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: Three-story hip-roof house, two-story porch/balcony, bay and ell present, but porch/bay are crude stick/box forms and window/shutter rhythm is sparse vs photo.
footprintProblem: none

Footprint point-in incl additions/ell. Weathered siding/cream trim plausible. Close but below bar.
