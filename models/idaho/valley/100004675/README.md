---
nrhp_ref: '100004675'
name: Johnson Flying Service Hangar
state: idaho
county: valley
city: McCall
address: 103 S. 3rd St.
gers_id: d0c25a98-494d-46ed-8e58-5a93c4e84e94
overture_version: 2
status: finished
held_reason: null
lon: -116.0961162
lat: 44.8955907
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004675.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004675.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004675
sculpt: sculpt.py
anchor:
  lon: -116.0961162
  lat: 44.8955907
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000082bf041324065dc071cd78b6a27246407b4fe5b427065dc09e6d7f78a772464043a3e0ce2a065dc09b4c26b8a27246404b13002d27065dc06eac1ff69d72464082bf041324065dc071cd78b6a2724640
  bbox:
  - -116.0963628
  - 44.8954456
  - -116.0959518
  - 44.8957358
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

# 100004675 — Johnson Flying Service Hangar

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.


## Evidence (Section 7 read; nomination photos viewed)

1932 Johnson Flying Service/Pioneer Hangar: one-story wood/metal gable-roof hangar 85x61 ft on concrete, corrugated-metal roof with narrow eaves/scalloped trim, SW facade full-length metal shed porch on four 6x6 posts over sidewalk, double 10-light entry, nine slider windows SW, NW non-operational three-segment cross-buck plank hangar doors with 6-light windows and track, SE four-segment corrugated hangar doors with storage extension NE, NE board-and-batten blank elevation. Photos viewed: overview, NW gable elevation (red, cross-buck doors), SW facade with PIONEER roof lettering (not modelled).

## Match decision

Top candidate score 106.3 point-in, named Sawtooth Flying Service, 520 m2 23.9x21.9 m vs documented 25.9x18.6 m plus porch/storage; decisive. Modelled at documented depth inset, porch/storage demoted.
Anchor = footprint ring vertex-mean (-116.0961162, 44.8955907), never the NRHP point
(-116.09608799999995, 44.89555300000006). Chosen candidate score 106.3, dist 0.0 m,
area 519.8 m2, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.65 'Sawtooth Flying Service'"].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.5x18.6 m block on footprint axes (u at 47°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 5.6 m / total 8.4 m from nomination form, documented dimensions
and photo proportion. Wall [0.48, 0.16, 0.13, 1], roof [0.78, 0.8, 0.8, 1], accent [0.9, 0.88, 0.82, 1], texture wood.
Gaps: Roof/sign lettering not modelled; SE storage simplified. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 100004675

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: SW facade has six slider windows rather than nine and roof PIONEER lettering is not modelled; SE storage extension simplified.
footprintProblem: none

85x61 ft gable hangar, full-length SW shed porch on four posts, NW three-segment cross-buck doors, SE four-segment doors, blank NE elevation, red walls and white corrugated roof match exterior photos; named point-in footprint.
