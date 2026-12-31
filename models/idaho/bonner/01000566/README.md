---
nrhp_ref: '01000566'
name: Olson, Charles A. and Mary, House
state: idaho
county: bonner
city: Sandpoint
address: 401 Church St.
gers_id: 650cd21c-7f12-4cb5-b69e-1ee373b35046
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.5521475
lat: 48.273802
eave_height_m: 4.1
total_height_m: 7.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000566.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000566.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000566
sculpt: sculpt.py
anchor:
  lon: -116.5521475
  lat: 48.273802
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d4b5f63e55235dc0e77283a10e234840e5d2f88557235dc0e77283a10e234840e5d2f88557235dc06c21c84109234840d4b5f63e55235dc06c21c84109234840d4b5f63e55235dc0e77283a10e234840
  bbox:
  - -116.552217
  - 48.27372
  - -116.552078
  - 48.273884
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000566 — Olson, Charles A. and Mary, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1915 Olson House: 1.5-story frame Craftsman bungalow, rectangular 51x29ft, inset front porch spanning width facing north/Church St, bay window east, wide gabled dormers both roof sides, weatherboard first story + shingle above/gables/dormers in contrasting colours, front gable roof with knee braces, porch door with beveled window flanked by fixed pane + one-over-one sash, four three-over-one windows in gable above porch, brick fireplace. Photo: bungalow behind trees, inset porch, dormer, bay.

## Match decision

Top candidate score 90 point-in-footprint, area 186.7m2, 18.1x10.3m vs documented 15.5x8.8m plus porch/bay. Rejected named neighbour 9.1m east.
Match confidence: high. Chosen GERS 650cd21c-7f12-4cb5-b69e-1ee373b35046 v2, score 90.0, dist 0.0m, area 186.7m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-116.552147500, 48.273802000), never the NRHP point [-116.55211613099999, 48.27380325400003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.1x10.3 m model on footprint axes (u at 90.0°, centre offset -0.0,0.0 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.1 m / total 7.4 m from nomination form, documented dimensions and photo proportion.
Wall [0.82, 0.76, 0.64, 1], roof [0.42, 0.4, 0.38, 1], accent [0.92, 0.9, 0.84, 1], texture clapboard.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. front-facing gable reorientation, wide dormers both slopes seated, inset full-width porch, east bay, four gable windows, knee braces, chimney seated. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Wide dormers both slopes enlarged (three sash across each dormer face, seated on dormer plane); four gable windows spread and full-size; front fixed/sash rhythm enlarged behind porch. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 01000566 Olson, Charles A. and Mary, House

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 2/2/2/3/4 = 2.6
Verdict: HELD
Largest discrepancy: Hipped roof instead of front-facing gable; small gabled dormers instead of wide dormers both slopes, floating chimney/dormer fragments and porch posts, X windows
footprintProblem: none

Footprint is point-in-footprint and bungalow scale is right, but inset full-width porch with fixed-pane/sash rhythm, east bay, four three-over-one gable windows and knee braces do not read. Several elements float clear of roof/walls in rotations.

Final scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Front gable, full-width porch, dormers both slopes, east bay and seated chimney fix stage-3 hip/floating failures, but dormers small not wide, 2 gable windows vs documented 4, front fixed/sash rhythm hidden
footprintProblem: none

Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Wider dormers, porch and east bay improved vs stage-5, but dormers show single sash not triple, gable windows fewer than documented four, front fixed/sash rhythm hidden
footprintProblem: none
