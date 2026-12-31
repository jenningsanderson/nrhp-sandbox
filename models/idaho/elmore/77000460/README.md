---
nrhp_ref: '77000460'
name: St. James Episcopal Church
state: idaho
county: elmore
city: Mountain Home
address: 305 N. 3rd, East
gers_id: e46d9159-7ce3-47b7-ba4d-feebf2172e8a
overture_version: 2
status: finished
held_reason: null
lon: -115.6939918
lat: 43.1334766
eave_height_m: 4.3
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000460.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000460.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000460
sculpt: sculpt.py
anchor:
  lon: -115.6939918
  lat: 43.1334766
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e208ade268ec5cc0b20c16f3189145408c99e9036eec5cc01fbb0b941491454087b13b936cec5cc02d4723fa10914540dd20ff7167ec5cc0bf982d5915914540e208ade268ec5cc0b20c16f318914540
  bbox:
  - -115.6942148
  - 43.1333306
  - -115.6938138
  - 43.1335739
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000460 — St. James Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
footprint_problem: merged — historic portion modelled at documented scale inset, additions demoted.

## Evidence (Section 7 read; nomination photos viewed)

1895 Gothic English-country brick church: abbreviated buttresses, lancet stained-glass windows, inset open belfry, fish-scale shingles in vestibule/nave gables and belfry, apse with memorial window. Photo viewed: side from north, steep nave roof, five lancets, small belfry near east end, buttresses between bays.

## Match decision

Top candidate score 57.3, exact name 'St James Episcopal Church', 7.7 m, but 414 m2/29.4x14.1 m is merged with later parish fabric; historic nave modelled at documented/photo scale inset within it (footprint_problem: merged), additions demoted/omitted. Rejected 1856 m2 unnamed block west.
Anchor = footprint ring vertex-mean (-115.6939918, 43.1334766), never the NRHP point
(-115.69397198599995, 43.133316025000056). Chosen candidate score 57.3, dist 7.7 m,
area 414.3 m2, evidence ['dist 7.7m', "name-sim 1.00 'St James Episcopal Church'"].

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.0x9.5 m block on footprint axes (u at 30°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.3 m / total 9.2 m from nomination form, documented dimensions
and photo proportion. Wall [0.55, 0.32, 0.24, 1], roof [0.3, 0.26, 0.24, 1], accent [0.78, 0.7, 0.58, 1], texture brick.
Gaps: Nave inset position within merged footprint is approximate; interior/apse window detail not modelled. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 77000460

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Historic nave inset position within the 414 m2 merged parish footprint is approximate; fish-scale shingle gables and apse memorial window are simplified.
footprintProblem: merged

Long brick nave, steep roof, five lancets per side between abbreviated buttresses, rounded apse, vestibule gable and small inset belfry match the north-side photo and text.
