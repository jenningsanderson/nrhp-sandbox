---
nrhp_ref: '84001019'
name: Ross Fork Oregon Short Lines Railroad Depot
state: idaho
county: bingham
city: Fort Hall
address: Agency Rd.
gers_id: b9643611-8751-4e83-91e4-35d6b6246012
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.4315635
lat: 43.0297325
eave_height_m: 3.9
total_height_m: 7.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001019.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001019.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001019
sculpt: sculpt.py
anchor:
  lon: -112.4315635
  lat: 43.0297325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002bf9d85da01b5cc09e961fb8ca834540b0592e1b9d1b5cc09e961fb8ca834540b0592e1b9d1b5cc03b8a73d4d18345402bf9d85da01b5cc03b8a73d4d18345402bf9d85da01b5cc09e961fb8ca834540
  bbox:
  - -112.431663
  - 43.029624
  - -112.431464
  - 43.029841
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001019 — Ross Fork Oregon Short Lines Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Ross Fork Oregon Short Line Depot: 1.5-story frame, shiplap white/yellow, rectangular with outset bay south, asphalt gable roof on figure-four brackets, wide enclosed eaves, bracket aprons in gables, two-over-two sash (upper gables, box bay three walls, north 4, west 3, south 4 west of bay), three sections west-east living quarters/office/freight, loading platform. Photo from southeast: long gabled frame depot, bracketed eaves, bay. Moved 1968, deteriorated at nomination.

## Match decision

Nearest candidate 13.6m, area 388.4m2, 24.0x16.2m on Agency Rd; score 26.4, assumptive nearest <=25m matching road. Rejected distant rural buildings 187m+.
Match confidence: medium assumptive. Chosen GERS b9643611-8751-4e83-91e4-35d6b6246012 v4, score 26.4, dist 13.6m, area 388.4m2, evidence ['dist 13.6m'].
Anchor = footprint ring vertex-mean (-112.431563500, 43.029732500), never the NRHP point [-112.43173182599998, 43.029512287000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.0x16.2 m model on footprint axes (u at 90.0°, centre offset 0.0,-0.0 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 3.9 m / total 6.6 m from nomination form, documented dimensions and photo proportion.
Wall [0.86, 0.8, 0.68, 1], roof [0.34, 0.32, 0.3, 1], accent [0.78, 0.62, 0.3, 1], texture clapboard.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. two-over-two sash at documented counts, outset bay with three-wall windows, brackets seated on frieze, gable aprons, loading platform/ramp. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Figure-four brackets enlarged and deepened (frieze + projecting blocks, gable aprons full width with brackets) so they no longer read as eave dots; roof/eaves narrowed. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 84001019 Ross Fork Oregon Short Lines Railroad Depot

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 3/2/3/3/3 = 2.8
Verdict: HELD
Largest discrepancy: X-marked sash and floating bracket dots along eaves; outset south bay, bracket aprons and loading platform barely read
footprintProblem: none

Long 1.5-story gabled frame depot massing is broadly right, but openings do not match documented two-over-two counts per face, figure-four brackets render as detached dots, and match is medium assumptive (nearest footprint) so footprint fit is only adequate.

Final scores: 4/3/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Long gabled depot, outset bay, platform and plain sash at documented counts improved vs stage-3, but bracket aprons still tiny eave dots and roof/eaves over-broad; medium assumptive match
footprintProblem: none

Final scores: 4/3/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Long gabled depot/bay/platform retained and bracket rows now visible vs stage-5 eave dots, but brackets still small, sash sparse on some faces, medium assumptive match
footprintProblem: none
