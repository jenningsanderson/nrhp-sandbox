---
nrhp_ref: '82000190'
name: Collister School
state: idaho
county: ada
city: Boise
address: 4426 Catalpa Dr.
gers_id: 23daac45-3682-4672-b270-58b358ef2800
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.24421509999999
lat: 43.6558178
eave_height_m: 9.0
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000190.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000190.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000190
sculpt: sculpt.py
anchor:
  lon: -116.24421509999999
  lat: 43.6558178
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000630d17b9a70f5dc0336b2920edd345407b4fe5b4a70f5dc09eedd11beed3454053211e89970f5dc0ec8a19e1edd345409be7887c970f5dc0d61bb5c2f4d345402ee3a6069a0f5dc0a69718cbf4d345402ee3a6069a0f5dc0ad889ae8f3d345401de38a8ba30f5dc0ee77280af4d3454035255987a30f5dc00b5d8940f5d345408c868c47a90f5dc07dd0b359f5d345402c7e5358a90f5dc004e78c28edd34540630d17b9a70f5dc0336b2920edd34540
  bbox:
  - -116.244711
  - 43.655674
  - -116.243621
  - 43.655925
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000190 — Collister School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-story stucco-over-brick and stone school, flat parapet roofline, left-of-center recessed arched entry, banks of large windows both floors, large shallow-arch window above entrance, course below parapet, keystones; 1948 small two-story flat-roofed wing at left with windowless street wall and decorative brick band, 1953 long low one-story wing at right with continuous metal-frame window bands (photo from southwest)"

## Match decision

Nearest outline 88x28 m L-plan converges with original school plus documented 1948 left and 1953 right wings in one footprint.
Chosen GERS 23daac45-3682-4672-b270-58b358ef2800 v1 score 36.8 dist 3.2 m
area 1948.5 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.24421509999999, 43.6558178), never the NRHP point
(-116.24399562199994, 43.655670275000034).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 9.0 m / total 9.7 m from documented dimensions
where given and photo proportion. Wall [0.82, 0.78, 0.7, 1], roof [0.4, 0.37, 0.33, 1],
accent [0.10, 0.14, 0.18, 1], texture stucco; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Original/1948/1953 junction positions from text and photo; rear elevations plain.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 2/2/2/3/3 = 2.4
Verdict: HELD
Largest discrepancy: recessed arched entry and large shallow-arch window above it are absent; original school is reduced to a small windowed segment between blank/deep wing masses
footprintProblem: none
L-plan footprint is plausible, but renders show no arch, no keystones, small sparse windows instead of banks of large windows, and wing proportions that bury the two-story original between the 1948 and 1953 additions seen in the southwest photo.
Fix round (stage-5): recessed arched entry built as dark arched doorway in pale arched surround with keystone on a projecting entry bay; large shallow-arch window (4.6 m) with keystone above it; banks of 3.0 m windows both floors; 1948 wing lowered/shallowed so the original reads first, 1953 window band widened. Scores/verdict unchanged; awaiting re-judge.

## Re-judge (stage-5)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: 1948 wing is a long blank mass that still buries the original school, whose arch reads token-small
footprintProblem: none
Stage-5 fix partly verified: recessed arched entry with keystone, shallow-arch window above it, banks of large windows on both floors, lowered 1948 wing and 1953 window band are all present in front/iso. The arch window reads near-rectangular, window banks are oversized black squares, rear and end elevations are largely blank, and wing proportions still overwhelm the two-story original in the southwest photo. L-plan footprint remains plausible.
