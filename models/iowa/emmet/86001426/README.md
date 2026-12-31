---
nrhp_ref: '86001426'
name: Thomsen Round Barn
state: iowa
county: Emmet
city: Armstrong vicinity
address: Off IA 15
gers_id: 098967fc-e189-4791-bde8-0143642c3530
status: held
held_reason: "IDENTITY GATE: GERS outline is an 8.3x12.5 m rectangle fragment (103.8 m2), not the documented 65-ft-diameter (308 m2) true-round plan; model overflows outline, centre approximate. Cupola correctly removed, but roof cone reads shallow with pale segment gaps at eave."
footprint_problem: too-small
lon: -94.49803800
lat: 43.34611450
eave_height_m: 7.5
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001426.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001426.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001426
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 1.5}
  footprint_problem: too-small
  held_reason: "IDENTITY GATE: GERS outline is an 8.3x12.5 m rectangle fragment (103.8 m2), not the documented 65-ft-diameter (308 m2) true-round plan; model overflows outline, centre approximate. Cupola correctly removed, but roof cone reads shallow with pale segment gaps at eave."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.49803800
  lat: 43.34611450
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000500000052b5dd04df9f57c07442e8a04bac454052b5dd04df9f57c06ce9d1544fac4540d45fafb0e09f57c06ce9d1544fac4540d45fafb0e09f57c07442e8a04bac454052b5dd04df9f57c07442e8a04bac4540
  bbox: [-94.498089, 43.346058, -94.497987, 43.346171]
publishable: false
---

# 86001426 - Thomsen Round Barn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held, HELD**. Nomination
Text+Photos PDFs digitized and read/viewed (cache-first, NPS pdfhost);
Mapillary not needed.

## Evidence (nomination/inventory description read; photos viewed)

- Inventory: 1911-12 true-round Illinois/Crouch type, diameter 65 ft, concrete foundation, cement-block 1st floor, board-and-batten, single-hip gambrel roof, wood shingles, central silo (interior); large metal cupola removed after windstorm.
- Photos: white drum over block base, big sliding door + hay door, small square windows, low-pitch conical gambrel roof, cupola present in 1971 photo but gone by nomination — not modelled.

## Match decision

Top candidate `098967fc` accepted on point-in-footprint identity only. **footprintProblem: severe — candidate is a 103.8 m2 rectangle (8.3x12.5 m) fragment, not the 65-ft-diameter (308 m2) true-round plan; no candidate in the list is round or full-size. Modelled as the documented 19.8 m-diameter round barn centred on the fragment's ring vertex-mean anchor, so the model deliberately overflows the GERS outline; anchor unverified and centre approximate.**

## Stages

1. Massing: True-round drum r=9.9 m, block base + white board-and-batten, two-pitch conical gambrel roof to 12.2 m, no cupola.
2. Openings/features: doors, windows, entrance features per evidence above.
3. Materials/refinement: bands/cornice/trim, palette below. Candidate = stage 3, HELD.

## Palette / heights

Wall [0.9, 0.88, 0.84, 1], roof [0.32, 0.3, 0.28, 1], accent [0.25, 0.22, 0.2, 1], texture clapboard.
Eave 7.5 m, total 12.2 m (photo proportion / documented size).

## Gaps

- Centre/anchor approximate (fragment footprint); judge should check siting.
- Gambrel profile approximated by two cones; door orientation from photo, compass assumed south.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.10 (massing/roof 4.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 1.5); footprint_problem: too-small; status: held. Largest discrepancy: IDENTITY GATE: GERS outline is an 8.3x12.5 m rectangle fragment (103.8 m2), not the documented 65-ft-diameter (308 m2) true-round plan; model deliberately overflows outline and centre is approximate. Small cupola stub remains though cupola was removed after windstorm. Fixes: Rematch/search latest Overture for round/full footprint or record no-footprint; remove cupola stub; sharpen two-pitch gambrel profile and hay door. Regression/detail: Openings sparse/regular as photographed; silhouette round drum+gambrel correct, cupola stub is a detail error vs nomination-era photos. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Removed cupola stub/cap entirely (cupola removed after windstorm); sharpened two-pitch gambrel break (lower cone to 10.6 m, upper cone from r=5.2 to total height); enlarged hay door. Regression: square windows regular; identity gate unchanged — footprint is still a rectangle fragment, rematch/no-footprint decision still owed, model not finished on this outline. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **HELD**, mean 3.10 (massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 1.5); footprint_problem: too-small; status: held; publishable: false. Prior mean 3.10 (+0.00). Largest discrepancy: IDENTITY GATE: GERS outline is an 8.3x12.5 m rectangle fragment (103.8 m2), not the documented 65-ft-diameter (308 m2) true-round plan; model overflows outline, centre approximate. Cupola correctly removed, but roof cone reads shallow with pale segment gaps at eave. Fixes: Rematch/search latest Overture for round/full footprint or record no-footprint; close roof segment gaps and steepen two-pitch gambrel profile. Regression/detail: Improved features (+0.5, cupola stub gone, hay door larger); regressed massing/roof (-0.5, shallow cone/pale eave gaps). Square windows regular; identity gate unchanged. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above.
