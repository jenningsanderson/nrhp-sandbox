---
nrhp_ref: '78001041'
name: Heigho, Col. E. M., House
state: idaho
county: adams
city: New Meadows
address: ID 55
gers_id: a84fbc12-59b5-47dd-af44-2791bdfeac99
overture_version: 2
status: finished
held_reason: null
lon: -116.281013475
lat: 44.97236245
eave_height_m: 6.9
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001041.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001041.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001041
sculpt: sculpt.py
anchor:
  lon: -116.281013475
  lat: 44.97236245
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f13389d5fa115dc063f5a2d1787c46409c887e6dfd115dc010f747ce787c4640498a236afd115dc05fa637ed737c4640689599d2fa115dc0b3a492f0737c4640f13389d5fa115dc063f5a2d1787c4640
  bbox:
  - -116.281093
  - 44.9722878
  - -116.280934
  - 44.9724371
publishable: true
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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
footprint_problem: none
---

# 78001041 — Heigho, Col. E. M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1911-12 2.5-story Georgian Revival painted red brick house (Farnsworth Hotel), outset center bay dominating facade with one-story portico, Roman Doric columns, framed second-story doorway to portico roof-balcony with iron balustrade, gable pediment with fanlight capping outset bay, pair of tall dormers flanking gable, gable returns, denticulated slight cornice, metal-covered gabled roof, double-hung sash with cut-stone sills and brick lintels, one-story sun porch wing off right (east) side with multi-light windows and hipped roof, one-story frame rear addition. Photo viewed: front from northwest, portico center-left, sun porch right foreground, dormers and fanlight pediment visible.

## Match decision

Point-in-footprint, score 90.0, dist 0.0 m, area 205.1 m2, Overture height 6.95 m; 12.47x16.46 m outline includes main block, east sun porch and rear frame addition, all inside footprint. Chosen GERS `a84fbc12-59b5-47dd-af44-2791bdfeac99` v2, score 90.0,
dist 0.0 m, area 205.1 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-116.281013475, 44.97236245), never the NRHP point
(-116.28097356199999, 44.97229778700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.47×16.46 m block(s) on footprint axes
   (u at 0.2°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupola
   as documented; lettering not modelled.

Heights eave 6.9 m / total 9.4 m from nomination form and
photo proportion. Palette wall [0.52, 0.24, 0.18, 1], roof [0.38, 0.4, 0.42, 1], accent [0.88, 0.85, 0.78, 1],
texture brick. Gaps: unseen elevations follow the documented rhythm;
approximations flagged in sculpt.py comments. Mapillary not used — NPS
text/photos were sufficient.

## Stage-5 fix (2026-12-30, judge HELD 3.40)

Rear one-story frame addition shrunk from full-width ~5.2 m deep to a
modest partial-width wing (6.4 m wide × 3.2 m deep, lower shed roof),
with exposed main-block rear wall and upper windows either side. Main
facade recessed to v=7.35 so the outset center bay (front v=8.05)
genuinely projects 0.70 m, carrying the portico/balcony door and
pediment fanlight; portico columns thickened toward Roman Doric.
Regression check: dormers, sun porch, fanlight, bay rhythm and heights
unchanged; four-azimuth render inspected. `rounds/stage-5.gltf` =
`candidate.gltf`. Awaiting re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 78001041

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
from four azimuths (own z-buffer render; wall texture has no baseColorFactor,
so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE constants) and
compared against Section 7 text and Photos sheet in cache-wave1-additions.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Rear one-story frame addition is modelled full-width and ~5m deep, dominating the rear as a motel-like shed wing, whereas Section 7/photo show a modest rear addition; the outset center bay is also flush with the facade plane, so only the portico projects.
footprintProblem: none — point-in-footprint, score 90.0, 205.1m2/12.47x16.46m outline includes main block, sun porch and rear addition, though the split between them is inferred

2.5-story Georgian Revival massing, gabled metal roof, tall dormers flanking the
pedimented center bay with fanlight, portico with columns/balcony balustrade,
east sun porch with hipped roof and multi-light windows, and red-brick/stone-trim
palette match Section 7 and the NW photo. Front bay rhythm is asymmetric (sun
porch compresses the right pair), side elevation is an invented regular 3-bay
rhythm, portico columns are thin sticks rather than Roman Doric, and the
denticulated cornice reads as a peg row. Fix rear-addition scale and outset-bay
projection to pass.

## Stage-5 re-judge — Final (independent, 2026-12-30)

Independent critical re-judge (not sculptor/fixer). Rendered
`rounds/stage-5.gltf` (= `candidate.gltf`, md5-verified) from four
azimuths with own z-buffer renderer and compared against Section 7
text and Photos in cache-wave1-additions, plus stage-3 for regression.
Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean>=3.5, none<3,
footprint>=3. Materials scored from sculpt.py WALL/ROOF/ACCENT/
TEXTURE constants (wall texture has no baseColorFactor).

Scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Outset center bay now projects 0.70 m but remains narrow (2.4 m) relative to the portico and the photo's dominating bay, front bay rhythm is still asymmetric where the sun porch compresses the east pair, the west side elevation is an invented regular 3-bay rhythm, and the denticulated cornice still reads as a peg row; sun-porch hipped roof reads thin.
footprintProblem: none — point-in-footprint, score 90.0, 205.1m2/12.47x16.46m outline includes main block, sun porch and rear addition, though the split between them is inferred

Stage-5 fixes verified in render: rear one-story frame addition is now
a modest partial-width wing (6.4x3.2 m, lower shed roof) instead of
the full-width ~5 m-deep shed, with exposed main-block rear wall and
upper windows either side; main facade recessed so the outset bay,
portico/balcony door and pediment fanlight genuinely project, and
portico columns are thickened toward Roman Doric. 2.5-story Georgian
Revival massing, gabled metal roof, tall dormers flanking the
pedimented bay, portico with balcony balustrade, east sun porch with
multi-light windows, and red-brick/stone-trim palette match Section 7
and the NW photo. Regression check vs stage-3: dormers, sun porch,
fanlight, bay rhythm, heights (eave 6.9/total 9.4 m) unchanged; no
regression found.
