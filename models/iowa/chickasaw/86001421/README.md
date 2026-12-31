---
nrhp_ref: '86001421'
name: George Darrow Round Barn
state: iowa
county: Chickasaw
city: Alta Vista vic.
address: County Rd. T76
gers_id: 890654d2-7d33-4fb3-a515-501306fb835a
status: held
held_reason: "IDENTITY GATE: listing Removed, barn likely demolished/altered; GERS candidate is a 118.7 m2 L fragment (19.5x6.7 m), not the 64-ft round barn, so footprint does not verify form/siting. Diamond tile pattern not legible in render and small apex finial remains."
footprint_problem: demolished
lon: -92.4964773
lat: 43.16431493
eave_height_m: 7.0
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001421.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001421.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001421
  nomination_digitized: true
quality:
  verdict: HELD
  mean: 2.80
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 1.0}
  footprint_problem: demolished
  held_reason: "IDENTITY GATE: listing Removed, barn likely demolished/altered; GERS candidate is a 118.7 m2 L fragment (19.5x6.7 m), not the 64-ft round barn, so footprint does not verify form/siting. Diamond tile pattern not legible in render and small apex finial remains."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.4964773
  lat: 43.16431493
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000070000003537f0b4c61f57c02b0428fc08954540d5cc5a0ac81f57c0c6c8edf208954540c38f7b04c81f57c0d981ceff069545402bc3b81bc41f57c0dfb4cf1907954540a840c120c41f57c0d8d7bad408954540a07719b4c61f57c037e0f3c3089545403537f0b4c61f57c02b0428fc08954540
  bbox:
  - -92.4965845
  - 43.1642761
  - -92.4963445
  - 43.1643367
publishable: false
---

# 86001421 - George Darrow Round Barn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photographs. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in.

## Evidence and match

Nomination read: 1916 true-round Iowa/King clay-tile barn, diameter 64 ft, height 50 ft, central clay-tile silo 11x48 ft, gambrel roof original wood shingles, milk house attached, diamond pattern in dark tile above main double doors, cupola lost, stanchions/stalls around silo. Photos viewed: round tile wall, conical/gambrel roof to silo, attached milk house, double doors. Listing status Removed (barn likely demolished/altered after listing). Match: candidate 890654d2 1.6 m from NRHP point but only 118.7 m2 L-shaped fragment. footprintProblem: SEVERE - outline is not the round barn (19.5x6.7 m fragment, probably a successor/other farm building); model is the documented 64-ft round barn centred on the anchor, shipped held pending judge; footprint does not verify the form.

Footprint: Overture 2026-12-16.0 GERS `890654d2-7d33-4fb3-a515-501306fb835a` v4,
118.7 m2. Anchor is the footprint ring vertex-mean
(-92.4964773, 43.16431493), embedded in `sculpt.py` as FOOTPRINTS
+ WKB. Nomination digitized at NPS pdfhost: true
(Text/Photos PDFs fetched cache-first and read/viewed).

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 2.60 (massing/roof 3.5, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 1.0); footprint_problem: demolished; status: held. Largest discrepancy: IDENTITY GATE: listing status Removed, barn likely demolished/altered; GERS candidate is a 118.7 m2 L fragment (19.5x6.7 m), not the 64-ft round barn, so footprint does not verify form/siting. Silo cap protrudes like a cupola though cupola was lost and silo is interior; diamond tile pattern above doors missing. Fixes: Do not finish on this footprint: verify extant/demolished status and siting, rematch or record no-model; remove protruding silo/cupola cap, add diamond tile pattern and clay-tile colour. Regression/detail: Doors/windows sparse-regular; round gambrel silhouette correct, protruding cap is silhouette detail error. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Removed protruding silo/cupola cap (silo kept interior below roof, flat roof cap only, roof cone to 14.8 m); clay-tile wall colour (0.55/0.30/0.20, brick texture, wall factor written); stepped diamond dark-tile pattern above double doors with door frame. Regression: windows regular. Identity gate unchanged — listing Removed, footprint fragment does not verify form/siting; extant/rematch decision still owed, not finished on this footprint. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **HELD**, mean 2.80 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 1.0); footprint_problem: demolished; status: held; publishable: false. Prior mean 2.60 (+0.20). Largest discrepancy: IDENTITY GATE: listing Removed, barn likely demolished/altered; GERS candidate is a 118.7 m2 L fragment (19.5x6.7 m), not the 64-ft round barn, so footprint does not verify form/siting. Diamond tile pattern not legible in render and small apex finial remains. Fixes: Do not finish on this footprint: verify extant/demolished status and siting, rematch or record no-model; enlarge diamond pattern, remove apex finial. Regression/detail: Improved features/materials (+0.5/+0.5): protruding silo/cupola cap gone, clay-tile colour reads. Windows regular; identity gate unchanged. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above.
