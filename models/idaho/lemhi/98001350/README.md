---
nrhp_ref: '98001350'
name: Lemhi Boarding School Girls Dormitory
state: idaho
county: lemhi
city: Lemhi
address: Hayden Creek Rd., 1/8 mi. SE of jct. with US 93
gers_id: 80884531-f9c6-4366-9b05-13cf3b158912
overture_version: 4
status: finished
held_reason: null
lon: -113.630723983
lat: 44.862060317
eave_height_m: 6.6
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001350.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001350.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001350
sculpt: sculpt.py
anchor:
  lon: -113.630723983
  lat: 44.862060317
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000307205ca5c685cc061167f805a6e4640e83235095e685cc014f538c2586e4640d5dbb0b75e685cc055f833bc596e46408d26176360685cc0cd621866576e46403bec74d65d685cc0647616bd536e464096404aec5a685cc0cdec4ed2576e4640307205ca5c685cc061167f805a6e4640
  bbox:
  - -113.630883
  - 44.8619305
  - -113.6305495
  - 44.8621369
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: unsure-match
---

# 98001350 — Lemhi Boarding School Girls Dormitory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story balloon-frame institutional building, irregular T plan, long axis primary elevation, rough ashlar sandstone foundation, narrow clapboard, intersecting hipped asphalt-shingle roof. Main elevation roughly south, five bays: west-end two-bay projection (top of T) with paired 2/2 sash, east recessed foot three bays with single 2/2 sash, four-panel door with transom nearest center, hipped one-story porch inset in crook of T with plain square posts, no railing, modern ramp; two hipped ventilation dormers per slope. East elevation (top of T) four bays, second-story door third bay from front (fire stair removed), brick chimney with flared corbeled cornice between first/second bays. Rear north five bays, two east bays projecting, rear door NE corner, crook doors both stories (rear porch removed), two more brick chimneys at east/west ends, vent dormers. West elevation foot of T, two bays. Plain corner boards/casings, molded soffit. Photos 1-2 viewed from SE and SW: porch in crook, paired west windows, stone foundation, chimneys.

## Match decision

Top candidate score 37.3, dist 2.7 m, area 303.2 m2, Overture height 5.45 m. ML outline is T-shaped (19.8 m long axis at 44.5 deg, stepped NW side, 17.4 m max depth) confirming T-plan; model blocks follow outline, SE facade treated as main (roughly south) with west projection, porch inset in crook and recessed east foot per Section 7/photos, inside footprint. Orientation of T top/foot vs compass labels in text is approximate in ML outline; flagged. Chosen GERS `80884531-f9c6-4366-9b05-13cf3b158912` v4, score 37.3,
dist 2.7 m, area 303.2 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-113.630723983, 44.862060317), never the NRHP point
(-113.63078855899994, 44.861939437000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.77×17.43 m block(s) on footprint axes
   (u at 44.5°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupola
   as documented; lettering not modelled.

Heights eave 6.6 m / total 8.7 m from nomination form and
photo proportion. Palette wall [0.48, 0.4, 0.33, 1], roof [0.4, 0.38, 0.36, 1], accent [0.78, 0.74, 0.66, 1],
texture clapboard. Gaps: unseen elevations follow the documented rhythm;
approximations flagged in sculpt.py comments. Mapillary not used — NPS
text/photos were sufficient.

## Stage-5 fix (2026-12-30, judge HELD 3.00)

T decomposition cleaned (cross block + recessed east foot) and the
intersecting hipped roof rebuilt as hand-built continuous planes: one
eave/ridge height, cross and long ridges meeting at a junction, valleys
from both re-entrant crook corners. West elevation windows now single
two-bay sash per Section 7 (were paired). Rear elevation reduced to the
documented five bays with NE rear door, adjacent sash, one infilled
ground window omitted, and stacked crook doors at both stories; no
invented regular rear rhythm. Chimneys now brick-toned (wall material)
with flared corbeled cornice boxes; vent dormers enlarged and seated on
the south/rear slopes. Regression check: porch/ramp, paired west-projection
and single east-foot sash, east four bays with upper door, foundation and
heights unchanged; four-azimuth render inspected. Orientation of T
top/foot vs compass labels remains approximate in the ML outline, as
flagged above. `rounds/stage-5.gltf` = `candidate.gltf`. Awaiting
re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 98001350

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
from four azimuths (own z-buffer render; wall texture has no baseColorFactor,
so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE constants) and
compared against Section 7 text and Photos sheet in cache-wave1-additions.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Intersecting hipped roofs read as two flat slabs at different heights rather than the continuous intersecting hips in the SE/SW photos, and the T top/foot orientation vs the text's compass elevations is approximate in the ML outline, so east/rear bay assignments are not outline-verified.
footprintProblem: unsure-match — T-shaped 303.2m2 outline at 2.7m, score 37.3, confirms T-plan but stepped side/orientation is approximate; block split inside outline is inferred

Two-story T-plan massing, five-bay main elevation with paired sash on the west
projection and single sash on the recessed east foot, porch inset in the crook
with posts and ramp, east four bays with second-story door, three chimneys and
ventilation dormers follow Section 7 in outline. But west elevation windows are
modelled paired where text says single two-bay sash, rear elevation is an
invented regular 4+3 rhythm missing the NE rear door and upper crook door,
chimneys are light accent rather than brick with corbeled cornices, vent
dormers are tiny boxes, and weathered clapboard/asphalt palette is only
approximate. Roof geometry and rear/west openings need fixing to pass.

## Stage-5 re-judge — Final (independent, 2026-12-30)

Independent critical re-judge (not sculptor/fixer). Rendered
`rounds/stage-5.gltf` (= `candidate.gltf`, md5-verified) from four
azimuths with own z-buffer renderer and compared against Section 7
text and Photos in cache-wave1-additions, plus stage-3 for regression.
Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean>=3.5, none<3,
footprint>=3. Materials scored from sculpt.py WALL/ROOF/ACCENT/
TEXTURE constants (wall texture has no baseColorFactor).

Scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Porch inset in the crook is narrower than the long porch spanning the recessed facade in the SE/SW photos and the modern ramp is a plain block rather than a sloped railed ramp; vent dormers sit low/sunk in the slopes, porch posts are round not plain square, and brick chimneys carry the wall (clapboard) material texture, so weathered-clapboard/asphalt palette remains approximate.
footprintProblem: unsure-match — T-shaped 303.2m2 outline at 2.7m, score 37.3, confirms T-plan but stepped side/orientation is approximate; block split inside outline is inferred, and T top/foot orientation vs the text's compass elevations is not outline-verified

Stage-5 fixes verified in render: intersecting hipped roof is now one
continuous roof (single eave/ridge height, cross and long ridges
meeting at a junction, valleys from both re-entrant crook corners)
instead of two flat slabs at different heights; west elevation windows
are single two-bay sash per Section 7 (were paired); rear elevation is
the documented five bays with NE rear door, adjacent sash, infilled
ground window omitted, and stacked crook doors at both stories, with
no invented regular rhythm; chimneys are brick-toned with flared
corbeled cornice boxes; vent dormers enlarged on south/rear slopes.
Two-story T-plan massing, five-bay main elevation (paired sash on west
projection, single sash on recessed east foot), porch in crook, east
four bays with second-story door, stone foundation band and heights
(eave 6.6/total 8.7 m) match Section 7 and photos. Regression check vs
stage-3: porch/ramp, main/east bay assignments, foundation and heights
unchanged; no regression found.
