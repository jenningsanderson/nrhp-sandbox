---
nrhp_ref: '94001366'
name: Asposas, James, House
state: idaho
county: nez-perce
city: Lewiston
address: 1610 Fifteenth Ave.
gers_id: d3070360-5117-4683-b891-5fcba5c5ae08
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.00881307
lat: 46.40483739
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001366.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001366.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001366
sculpt: sculpt.py
anchor:
  lon: -117.00881307
  lat: 46.40483739
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000461cfc0e8f405dc036296096d13347403a4030478f405dc036296096d133474010c182458f405dc06a08d858d33347402d1cad0f90405dc0ffc7ae59d333474063bc410f90405dc00b8ad5d5d3334740b583b64192405dc0f34707dad333474074c23a4492405dc0b97d456dd1334740f1fdc34c91405dc08ffe976bd13347407a9cb34f91405dc01fc5ef5cce334740cfbaeb118f405dc03707be58ce334740461cfc0e8f405dc036296096d1334740
  bbox:
  - -117.0089274
  - 46.4047347
  - -117.0087316
  - 46.4049027
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001366 — Asposas, James, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Two-story, coursed stone foundation, narrow wood clapboards, bar-tile roof (not original), symmetrical cross-gable, two one-story hipped ells south rear, one-story porch north wrapping NW corner on six Tuscan columns, turned balusters, triangular pediment over entrance, open porch east half south, cutaway bays NE corner/east walls with fixed center windows, Palladian window center broad north gable second story, eave brackets, cornice returns east/west gables. Photo: north facade, porch, Palladian gable. Name spelled Asposas in NRIS, Aspoas in nomination.

## Match decision

ASSUMPTIVE nearest<=25m matching Fifteenth Ave sequence: chosen d3070360 v4 score33.9 dist6.1m area217m2, between McLaren (1602) and Hester (1622) point-in footprints, consistent with 1610 address order. Rejected 625b9018 (Hester, point-in for 94001365) and 0f6386d5 (McLaren) — duplicate-claim grouping resolved by address sequence.
Anchor = footprint ring vertex-mean (-117.008813070, 46.404837390), never the NRHP point
(-117.00866507099994, 46.404891312000075). Overture 2026-12-16.0, GERS d3070360-5117-4683-b891-5fcba5c5ae08 v4,
score 33.9, dist 6.1m, area 217.3m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 15.0x18.5 m frame u at 0° (see sculpt.py), roof/tower massing per nomination. Front north +v; main block north, rear ells south demoted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 6.6 m / total 9.6 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.83, 0.79, 0.69, 1], roof [0.45, 0.3, 0.24, 1], accent [0.92, 0.89, 0.83, 1], texture clapboard.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

Stage-5 fix (judge defects): plain dark sash/arch openings via local seated-box helpers (outward from historic block centre, no fan/X muntins); cross-gable ridge lowered so it no longer dominates; Palladian centre + side sash seated in the broad north gable, porch pediment trim/fascia and six s.cyl Tuscan columns, side windows reseated on main-block faces only (detached fragment removed), brackets under front eave only. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. FOOTPRINTS/anchor unchanged. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.
footprintProblem: unsure-match — assumptive by Fifteenth Ave sequence, dist 6.1m

## Judge reviews

# Independent judge — 94001366

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Front cross-gable roof dominates and Palladian/porch pediment read weakly; small detached window fragment at side.
footprintProblem: unsure-match — assumptive by Fifteenth Ave sequence, dist 6.1m

Cross-gable, wrap porch, rear ells and bar-tile roof present; match and front detail cap score.

## Independent re-judge (stage-5)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Rust-brown cross-gable and flat rear-ell roofs dominate; Palladian window and porch pediment read weakly.
footprintProblem: unsure-match
