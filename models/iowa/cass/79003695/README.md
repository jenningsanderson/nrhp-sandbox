---
nrhp_ref: '79003695'
name: Griswold National Bank
state: iowa
county: Cass
city: Griswold
address: Main and Cass
gers_id: ec43fdbc-b4e2-455c-b88d-86af9342f62c
status: held
held_reason: "Below bar (mean 2.60) and footprint fit 2.0: 844.7 m2 merged downtown outline vs documented 25x43 ft bank; cut NE corner/BANK pediment still not legible in render, hoods/windows fragment into shards, east elevation near-blank."
footprint_problem: too-big
lon: -95.14311690
lat: 41.23439220
eave_height_m: 7.6
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003695.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003695.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003695
quality:
  verdict: HELD
  score: 2.60
  mean: 2.60
  scores: {massing_roof: 3.0, openings_bays: 2.5, features: 2.5, materials_color: 3.0, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: "Below bar (mean 2.60) and footprint fit 2.0: 844.7 m2 merged downtown outline vs documented 25x43 ft bank; cut NE corner/BANK pediment still not legible in render, hoods/windows fragment into shards, east elevation near-blank."
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W3-12; agent ce4e0cf6-c0e8-48e8-ab68-aa1b0f7e6745"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.14311690
  lat: 41.23439220
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000900000099fb9a9b25c957c050fae70e079e44409054956c2bc957c0f6f69d15079e4440d83109722bc957c07fd12f5bfc9d444014f4cdec29c957c055528259fc9d4440b5d48beb29c957c018004ffffe9d4440e55e605628c957c0ef80a1fdfe9d44401bfff45528c957c01814bcd7ff9d4440b759619f25c957c0c51561d4ff9d444099fb9a9b25c957c050fae70e079e4440
publishable: false
---

# 79003695 - Griswold National Bank

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself; clean
final script). Rounds: rounds/stage-1.gltf (massing), stage-2.gltf
(+openings/features), stage-3.gltf (+materials/refinement = candidate).
render.png via pipeline/render_gltf_png.py, compared with nomination photos.
No generic generator, no photo textures. Mapillary not needed (NPS photos
sufficient). Status: **held**, verdict **HELD** (independent judge, did not sculpt, 2026-12-31 Iowa W3-12). Held_reason: Below bar (mean 2.40) and footprint fit 2.0: 844.7 m2 merged downtown outline vs documented 25x43 ft bank; render shows prominent dark hip roof, no readable cut-corner BANK pediment/bracketed cornice, broken triangular window hoods.

## Evidence (nomination Section 7 read; photos viewed)

1885, 25x43 ft, two-storey soft red brick on stone foundation, cut NE-corner entrance, Main (north) facade 3 bays, side 4 bays, round-arched first-floor and segmental second-floor windows with large square metal hoods, bracketed metal cornice rising to triangular BANK pediment over corner, corbelled chimney panels on east side, basement door east, upper-floor door north. Photos (Jan 1978, NE and north): confirms cut corner, hoods, pediment, adjoining lower blocks west/south.

## Match decision

Top candidate point-in-footprint but 844.7 m2 merged downtown block vs documented 25x43 ft (100 m2); bank modelled at documented size in NE corner of outline (u 8.8..16.4, v 8.9..22.0), rest of outline left empty. Candidate score 90.0, dist 0.0 m, area
844.7 m2. footprint_problem: **too-big**. Anchor unverified.

## Stages

1. Massing per evidence above.
2. Openings/features per evidence above.
3. Materials/refinement: foundation/cornice/trim bands, palette wall
[0.62, 0.32, 0.24, 1], roof [0.35, 0.3, 0.28, 1], accent [0.25, 0.2, 0.18, 1], texture brick.
Eave 7.6 m, total 8.5 m (photo proportion).

## Gaps

Exact position within merged outline inferred from NE-corner entrance/Main St frontage; roof form behind cornice not described (flat cap assumed); BANK lettering not modelled.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Systemic stage-5 fix: regular rectangular windows emitted as single quads
(not centroid fan-triangles that the painter-sorted renderer overdrew as
irregular shards -- the judge's regular-window regression), sculptor centre
set to plan centre so outward offsets point out, openings/bands proud of
1.2 m wall panels, dark accent glazing with trim only as frame border.
Bespoke judge fixes: Flat segmented roof slabs behind a continuous bracketed cornice (was fan-cap reading as prominent dark hip), proud cornice brackets N+E, explicit cut NE corner with enlarged triangular BANK pediment + inner BANK field panel (lettering not modelled) and door hood, large square metal hoods both floors N+E (east second-floor hoods added), corbelled east chimney panels enlarged with stepped caps. Footprint remains too-big (844.7 m2 merged block, bank at documented 25x43 ft in NE corner), anchor unverified.
Regression check: bay rhythm/heights otherwise unchanged, no invented
statue/spire/signage, windows regular in re-render. Saved
`rounds/stage-5.gltf` (= candidate), re-rendered `render.png` and viewed it.
Status remains **held** pending independent re-judge; quality scores above
are the unchanged stage-3 judge scores (see JUDGE.md). Index/county README
sync is coordinator's.

## Independent Re-Judge — stage-5, 2026-12-31 Iowa W3-12 (did not sculpt)

Agent: ce4e0cf6-c0e8-48e8-ab68-aa1b0f7e6745. Scores: massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 2.0; mean 2.60. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: too-big. publishable: false.

Stage-5 render vs NPS Jan 1978 NE/north photos + Section 7: flat roof behind cream cornice and red-brick two-storey block improve massing, but identity still fails — cut NE corner and triangular BANK pediment are not legible (corner reads as white shards), large square hoods fragment, round/segmental windows still render as irregular black/cream triangles, corbelled east chimney panels not readable, one elevation near-blank. Regression/detail: window-shard regression persists despite quad fix on this building; pediment neither statue nor spire, simply unreadable. Largest discrepancy: corner/pediment + regular arched sash with square hoods. Footprint too-big (merged block, bank at documented size in NE corner), anchor unverified.

README quality/status updated to this re-judge; index/county README sync is coordinator's.
