---
nrhp_ref: '100007005'
name: E. J. Bullock Block
state: vermont
county: Bennington
city: Readsboro
address: 7012 Main St.
gers_id: b5eaea24-b828-4427-b2b8-a4c0a597ed75
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; NPS not digitized,
  substitute summary only: steep dormered mansard with dormer rhythm, enlarged pyramidal tower and ground-floor
  storefronts with sign band now read. Remaining: tower is set back/floats behind the mansard rather than
  over the front central bay, side/rear walls are large blank expanses with sparse hourglass/triangular
  windows, and recessed centre/store entries collapse to black voids.'
lon: -72.948515325
lat: 42.7720482
eave_height_m: 9.6
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007005.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007005.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007005
  substitute: Wikipedia summary of nomination (NPS pdfhost not digitized)
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; NPS not digitized,
    substitute summary only: steep dormered mansard with dormer rhythm, enlarged pyramidal tower and ground-floor
    storefronts with sign band now read. Remaining: tower is set back/floats behind the mansard rather
    than over the front central bay, side/rear walls are large blank expanses with sparse hourglass/triangular
    windows, and recessed centre/store entries collapse to black voids.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -72.948515325
  lat: 42.7720482
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002dfaf9a5b43c52c0e0748181d662454067518eb8b63c52c066e14625d06245408ca60e4db43c52c0a87ae871ce6245401cafe53ab23c52c0220e23ced46245402dfaf9a5b43c52c0e0748181d6624540
  bbox:
  - -72.9486524
  - 42.7719252
  - -72.9483783
  - 42.7721712
publishable: false
---

# 100007005 — E. J. Bullock Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 9e4c4c24d3d1bf6e022a20b4df320bce), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 1891 Second Empire 3-story wood-frame commercial block, dormered mansard roof, pyramidal tower over front central bay (substitute: Wikipedia summary of nomination; NPS pdfhost not digitized).
- Ground-floor storefronts either side of recessed centre entrance, each with recessed entry flanked by large four-pane windows; offices above, hall third floor.

## Match decision

matched score 115, point-in-footprint, exact name 'E. J. Bullock Block'. Footprint problem: none.
Anchor = footprint ring vertex-mean (-72.948515325, 42.7720482), never the NRHP point.
Eave 9.6m, total 15.0m; Overture height 13.8.

Materials gap/substitute: Wikipedia summary of nomination (NPS pdfhost not digitized)

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 2.5,
openings_bays 2.5, features 2.5, materials_color 3,
footprint_fit 4). Largest discrepancy: NPS not digitized, substitute summary only: dormered Second Empire mansard renders as a shallow hipped roof with no dormer rhythm, pyramidal tower over front central bay is small and set back, ground-floor storefronts/recessed centre entrance are narrow slits, and side/rear walls are largely blank.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Shallow hip replaced by a steep two-tier dormered mansard (steep lower slope, shallow cap, cornice band) with a regular dormer rhythm on all four slopes; pyramidal tower over the front central bay enlarged and brought forward with cornice band and arched tower window; ground floor rebuilt as storefronts — large four-pane windows flanking recessed store entries either side of a recessed centre entrance, under a storefront cornice/sign band; side/rear upper walls given regular window rows.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 9e4c4c24d3d1bf6e022a20b4df320bce). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
