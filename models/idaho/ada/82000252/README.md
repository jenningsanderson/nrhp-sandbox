---
nrhp_ref: '82000252'
name: Waymire, C. H., Building
state: idaho
county: ada
city: Boise
address: 1521 N. 13th St.
gers_id: 6d8d0a8f-c902-4344-a086-60c6aa2e59d9
overture_version: 1
status: finished
held_reason: null
lon: -116.2036348857143
lat: 43.63006891428571
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000252
sculpt: sculpt.py
anchor:
  lon: -116.2036348857143
  lat: 43.63006891428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000008c18d1d1050d5dc0b7a1180fa5d04540aa7697d5050d5dc0b6c3ba4ca8d04540e822cf3f0b0d5dc09249fc40a8d045405f84df3c0b0d5dc04ceb257ca5d045403d2d9a29080d5dc0f3e7db82a5d0454073cd2e29080d5dc03a24100aa5d0454049206f03080d5dc03a24100aa5d045408c18d1d1050d5dc0b7a1180fa5d04540
  bbox:
  - -116.2038116
  - 43.6300366
  - -116.2034802
  - 43.6301361
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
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

# 82000252 — Waymire, C. H., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

34-by-80ft two-story flat-roofed business block of rock-faced cast stone, short front facing North Thirteenth at southwest corner of Thirteenth and Eastman, central shop entrance plate glass with prism mezzanine lights, corner display window, secondary stair entrance left, wide smooth frieze between stories, single window over secondary entrance and two pairs over storefront, series along side wall, smooth band and outset cornice with attic vents and C. H. Waymire lettering, rear frame stairs/sleeping porches. Photo view from east-northeast.

## Match decision

Chosen 6d8d0a8f named Hyde and Seek dist0.1 area267m2 vs documented 253m2, outline includes rear porch notch; Vince's Barber Shop segment and southern block rejected. Hence none. Extant 2019.
Anchor = footprint ring vertex-mean (-116.2036348857143, 43.63006891428571), never the NRHP point
(-116.20365707999997, 43.63005005600007).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0.3 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 7.6 m / total 8.3 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.72, 0.68, 0.6, 1], roof [0.46, 0.44, 0.42, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Lettering not modelled; rear sleeping porches as plain balcony slab.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000252 Waymire, C. H., Building (stage-3)
Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Storefront is one dark slab without central entrance/prism-light subdivision and rear frame porches are token posts.
footprintProblem: none
Evidence: NPS/photo: 34x80 ft two-story flat-roof rock-faced cast-stone block, central shop entrance plate glass/prism mezzanine, corner display, secondary stair entrance, wide frieze, one window plus two pairs above, side series, cornice/attic vents. Render: mass, five front upper windows, side series, bands/cornice and ashlar texture apt; footprint 267 m2 vs documented 253 m2. Candidate==stage-3.
