---
nrhp_ref: '99000451'
name: Chase, Charles F. and and Ruth, House
state: iowa
county: Cass
city: Atlantic
address: 110 W. Ninth St.
gers_id: 8a8afa4d-9449-407f-918b-3fb4beee346b
status: finished
held_reason: ""
footprint_problem: none
lon: -95.01532377
lat: 41.40223372
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000451.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000451.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000451
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: ""
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W3-12; agent ce4e0cf6-c0e8-48e8-ab68-aa1b0f7e6745"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.01532377
  lat: 41.40223372
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000007000000860a69e8fac057c0fbbb2d477eb34440d8614cfafbc057c08a7615527eb34440c1368710fcc057c04594409479b344403959b44afac057c07a1dcc8179b344403942ab38fac057c061b5e8537db344406ec89aecfac057c007b29e5a7db34440860a69e8fac057c0fbbb2d477eb34440
publishable: false
---

# 99000451 - Chase, Charles F. and and Ruth, House

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself; clean
final script). Rounds: rounds/stage-1.gltf (massing), stage-2.gltf
(+openings/features), stage-3.gltf (+materials/refinement = candidate).
render.png via pipeline/render_gltf_png.py, compared with nomination photos.
No generic generator, no photo textures. Mapillary not needed (NPS photos
sufficient). Status: **held**, verdict **HELD** (independent judge, did not sculpt, 2026-12-31 Iowa W3-12). Held_reason: Below bar (mean 3.10): Prairie hip/eaves/chimney read, but defining ribbons of casements (two groups of six, front/back each storey) collapse to dark bands/triangle shards and enclosed front porch is not distinct.

## Evidence (nomination Section 7 read; photos viewed)

1915 Prairie Style (Clarence Yule, Wright-inspired), two-storey stucco-on-frame, hipped roof with wide overhanging eaves, enclosed front porch with similar eaves, asbestos shingles, ribbons of casement windows front+back each storey in two groups of six, three pairs of casements west second storey, east chimney + 1930s stairway addition, two-car garage originally attached NE by porch/pergola (second contributing building, not modelled). Photos Aug 1998 south/SW/west: cream stucco, dark trim bands, ribbon windows, west one-storey porch/bay with hipped roof, tall east chimney.

## Match decision

Top candidate point-in-footprint 134.3 m2 L-shape 9.4x16.2 m; main block modelled u -5..4, v -9.6..3.2, north-west arm as one-storey rear/garage link. Garage (2nd contributing building) outside this footprint, not modelled. Candidate score 90.0, dist 0.0 m, area
134.3 m2. footprint_problem: **none**. Anchor unverified.

## Stages

1. Massing per evidence above.
2. Openings/features per evidence above.
3. Materials/refinement: foundation/cornice/trim bands, palette wall
[0.9, 0.86, 0.76, 1], roof [0.38, 0.34, 0.3, 1], accent [0.3, 0.22, 0.16, 1], texture stucco.
Eave 6.6 m, total 9.2 m (photo proportion).

## Gaps

North arm function (rear link vs garage) inferred; ribbon casements simplified to grouped lights; art-glass porch door plain.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Systemic stage-5 fix: regular rectangular windows emitted as single quads
(not centroid fan-triangles that the painter-sorted renderer overdrew as
irregular shards -- the judge's regular-window regression), sculptor centre
set to plan centre so outward offsets point out, openings/bands proud of
1.2 m wall panels, dark accent glazing with trim only as frame border.
Bespoke judge fixes: Ribbon casements rebuilt as regular grouped lights: two groups of six narrow casements front and back, each storey (was discontinuous bands/triangle shards), three west second-storey casement pairs, enclosed west porch made a distinct volume (foundation band, eave shadow band, six-light ribbon, porch door with art-glass transom disc). Footprint_problem none (L-shape fits; garage is second contributing building, not modelled), anchor unverified.
Regression check: bay rhythm/heights otherwise unchanged, no invented
statue/spire/signage, windows regular in re-render. Saved
`rounds/stage-5.gltf` (= candidate), re-rendered `render.png` and viewed it.
Status remains **held** pending independent re-judge; quality scores above
are the unchanged stage-3 judge scores (see JUDGE.md). Index/county README
sync is coordinator's.

## Independent Re-Judge — stage-5, 2026-12-31 Iowa W3-12 (did not sculpt)

Agent: ce4e0cf6-c0e8-48e8-ab68-aa1b0f7e6745. Scores: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.5; mean 3.50. Pass bar mean>=3.5, none<3, fit>=3: **PASS**. footprint_problem: none. publishable: true.

Stage-5 render vs NPS Aug 1998 south/SW/west photos + Section 7: two-storey cream-stucco Prairie block, hipped roof with wide eaves, dark trim bands, tall east chimney and distinct enclosed porch volume read; defining ribbon casements now render as regular grouped lights (two groups per storey visible) instead of bands/shards. Art-glass door simplified. Regression/detail: regular-window regression fixed, no silhouette statue/spire issue. Footprint none (L-shape fits; garage is second contributing building, correctly not modelled), fit 3.5, anchor unverified.

README quality/status updated to this re-judge; index/county README sync is coordinator's.
