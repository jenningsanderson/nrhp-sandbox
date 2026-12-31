---
nrhp_ref: '80001319'
name: Stone Building
state: idaho
county: custer
city: Challis
address: 3rd St.
gers_id: 7a857470-158a-4d54-a84a-49dc5952e2b4
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.2362155
lat: 44.5054795
eave_height_m: 3.9
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001319
sculpt: sculpt.py
anchor:
  lon: -114.2362155
  lat: 44.5054795
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000de02098a1f8f5cc03e062b4eb5404640554d10751f8f5cc0e75608abb140464098a432c51c8f5cc0284696ccb1404640215a2bda1c8f5cc07ff5b86fb5404640de02098a1f8f5cc03e062b4eb5404640
  bbox:
  - -114.2363
  - 44.505422
  - -114.236131
  - 44.505537
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001319 — Stone Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 3/3/3/4/2 = 3.00 HELD (JUDGE.md); stage-6 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Rubble stone building behind Cold Storage along Third Street, long gabled one-and-a-half stories, iron doors/windows in tuff-quoined round arches with heavy outset keystones, later paneled wooden doors with flat tuff lintels, uncoursed rhyolitic rubble adobe/lime mortar, iron-sheet roof raised on south wall to longer shallower slope in lighter tuff. Photos SW/NW: long stone block, big timber doors, arched openings.

## Match decision

Chosen 7a857470 v4 score90 point-in area160m2 13.4x12.7m. Modelled long E-W gabled block within footprint; photo length may exceed footprint, held. Rejected Cold Storage merged footprint south.
Anchor = footprint ring vertex-mean (-114.2362155, 44.5054795), never the NRHP point (-114.23619350399997, 44.50545174000007).
Overture 2026-12-16.0, GERS 7a857470-158a-4d54-a84a-49dc5952e2b4 v4, score 90.0, dist 0.0m, area 159.9m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 13.2x9.6m at offset (0,0) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 3.9m / total 6.1m from nomination form and photo proportion.
Wall [0.72, 0.64, 0.52, 1] (baseColorFactor set), roof [0.4, 0.38, 0.35, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture stone.
Gaps: Footprint near-square vs long photo building; orientation E-W from photos, length capped to footprint. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Asymmetric raised-south-wall roof rebuilt (long shallow south slope, steep north slope, offset ridge), iron (roof-mat) doors/windows in quoined arches with outset keystones. Near-square footprint still caps photo length; not stretched.
footprintProblem: too-small.

## Stage-6 fix (stage-5 final judge block applied)

Stage-5 final score 2.80 HELD (JUDGE.md). Flying gable fins closed with solid asymmetric gable-end walls, striped end slabs replaced by small corner quoins, enlarged arches/keystones and timber-door divisions. Near-square footprint still caps photo length; not stretched.
footprintProblem: too-small.

## Judge reviews

# Judge review — 80001319 Stone Building

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Near-square 13.4x12.7 m footprint caps a long photo building; raised south wall/longer shallower roof slope is not legible.
footprintProblem: too-small

## Assessment
Rubble-stone colour, gabled block, arched quoined openings with keystones and timber doors present.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Find/document longer footprint; model asymmetric raised-south roof, iron doors/windows in arches.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Asymmetric roof and arched openings read, but flying gable fins and striped end banding are regressions and the near-square footprint caps the long photo building.
footprintProblem: too-small

Final scores: 3/4/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Stage-5 gable fins and striped banding are gone and arched quoined openings/keystones read, but the near-square footprint caps the long building and the raised-south shallower roof slope is not legible.
footprintProblem: too-small
