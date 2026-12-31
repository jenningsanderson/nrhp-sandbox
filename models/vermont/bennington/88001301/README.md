---
nrhp_ref: '88001301'
name: Bennington Railroad Station
state: vermont
county: Bennington
city: Bennington
address: Depot and River Sts.
gers_id: 2ff9aa70-3da5-4687-a6ef-471617a0b4ed
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Shrinking to the
  documented 112.5ft station with semicircular apse/semiconical roof, enclosed porte-cochere, platform
  canopy, wide eaves, marble dormers and arched diamond-transom windows fixes the stage-3 oversize/squared-apse
  discrepancy; still held because the footprint merges canopy/porte-cochere and squares the apse so footprint
  fit stays below the pass bar, the hip roof/eaves slab dominate the low walls, and apse/dormer detail
  is barely readable in the render.
lon: -73.1989923
lat: 42.881645873684214
eave_height_m: 4.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001301.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001301.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001301
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Shrinking to the
    documented 112.5ft station with semicircular apse/semiconical roof, enclosed porte-cochere, platform
    canopy, wide eaves, marble dormers and arched diamond-transom windows fixes the stage-3 oversize/squared-apse
    discrepancy; still held because the footprint merges canopy/porte-cochere and squares the apse so
    footprint fit stays below the pass bar, the hip roof/eaves slab dominate the low walls, and apse/dormer
    detail is barely readable in the render.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
footprint_problem: footprint merges porte-cochere/platform canopy and squares the semicircular apse
sculpt: sculpt.py
anchor:
  lon: -73.1989923
  lat: 42.881645873684214
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000004620031ebd4c52c0977d0d77e4704540507a956bc04c52c03eae0d15e3704540886e51c1bc4c52c02a53cc41d070454076d8e9acbb4c52c066998fb5d0704540175ae729bc4c52c05298f738d37045400cb265f9ba4c52c0b15879b8d3704540db2a2dc8bb4c52c050864fdfd770454087e17e1bbd4c52c00f0d8b51d770454022307b7ebd4c52c08b0e924fd9704540c3cb1d47bd4c52c08bb26d07d9704540765f84dfbc4c52c01a3f43eed8704540b17ad168bc4c52c0bb360affd87045404d593cabbb4c52c097a2a6a7d97045407c98bd6cbb4c52c0435c9434da704540d684fe53bb4c52c0a8ab3b16db704540e2010a9abb4c52c03c37c87fdc7045408f931d76ba4c52c01e7a41fadc7045407df77deeba4c52c02ec55565df704540c949720abc4c52c035400eefde7045404620031ebd4c52c0977d0d77e4704540
  bbox:
  - -73.1992444
  - 42.8813555
  - -73.1988807
  - 42.8819722
publishable: false
---

# 88001301 — Bennington Railroad Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 5bf5b3c1b0a9ffd6a2ae797344d8a728), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 1897-98 Richardsonian Romanesque station, 1 story + attic, apsidal plan with semicircular south elevation/semiconical roof, rock-faced blue marble ashlar, 112.5ft long (Sec.7).
- Eaves 13.5ft with 6ft overhang, ridge ~15ft above eaves, gray slate hip roof, marble gabled dormers each slope, enclosed porte-cochere east, single-light windows with diamond-paned transoms, platform canopy west.

## Match decision

matched score 63.8, 1.2m, exact name. Footprint problem: footprint merges porte-cochere/platform canopy and squares the semicircular apse.
Anchor = footprint ring vertex-mean (-73.1989923, 42.881645873684214), never the NRHP point.
Eave 4.4m, total 9.6m; Overture height 8.1.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.50/5** (massing_roof 2.0,
openings_bays 2.5, features 2.5, materials_color 3.5,
footprint_fit 2.0). Largest discrepancy: Model fills the merged footprint at ~58m long vs documented 112.5ft (34.3m); semicircular south apse and semiconical roof are squared off into a plain hip, porte-cochere/platform canopy become generic columned slabs, and diamond-paned transoms are absent.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Model shrunk from the ~58m merged-footprint fill to the documented 112.5ft (34.3m) station: main block with semicircular apse (cylinder) and semiconical roof at the south end, enclosed porte-cochere at the east end, platform canopy on columns along the long side, wide eaves overhang, marble gabled dormers on both slopes, and arched windows with diamond-paned transoms (mullioned) on both long faces and the apse. Footprint still merges canopy/porte-cochere and squares the apse, flagged.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 5bf5b3c1b0a9ffd6a2ae797344d8a728). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
