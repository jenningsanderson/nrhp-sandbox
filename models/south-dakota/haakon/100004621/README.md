---
nrhp_ref: '100004621'
name: Midland Depot
state: south-dakota
county: Haakon
city: Midland
address: 400 blk. of Main St.
gers_id: 235b76cd-58c2-4596-8515-0eea31474590
status: held
held_reason: "held: footprint fit 2.5 (placement centred by inference in oversize envelope, unverified) despite stage-5 mean 3.50; sign boards inverted vs photos"
footprint_problem: oversize
lon: -101.156539175
lat: 44.07028595
eave_height_m: 4.5
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004621.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004621.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004621
sculpt: sculpt.py
anchor:
  lon: -101.156539175
  lat: 44.07028595
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json top candidate)
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000000951bea0054a59c01cb1169f02094640aa4885b1054a59c09128b4acfb08464057f43dd9034a59c02ced79a3fb084640ec9c0bc8034a59c0b775dc95020946400951bea0054a59c01cb1169f02094640
  bbox: [-101.1565975, 44.0701794, -101.1564808, 44.0703925]
quality:
  verdict: HELD
  score: 3.50
  footprint_fit: 2.5
  massing_roof: 4.0
  openings_bays: 4.0
  features: 3.5
  materials: 3.5
  held_reason: "held: footprint fit 2.5 (placement centred by inference in oversize envelope, unverified) despite stage-5 mean 3.50; sign boards inverted vs photos"
  review_status: independent re-judge 4fae2dca-29c0-4802-b48f-d00a88e1c521 2026-12-31 (stage 5, see JUDGE.md); stage-3 judge 8ee955c5-1ec5-4088-a2d0-be4f69180e1d
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 100004621 - Midland Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` = stage 3; `rounds/stage-{1,2,3}.gltf` saved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, azimuth -45) and visually compared with nomination photos/text. No generic generator, no photo textures. Status: **held** (HELD, mean 3.20, independent judge 2026-12-31, see JUDGE.md), publishable false.

## Evidence

NPS Text PDF read Section 7 (Photos PDF not digitized; 21 photos embedded in Text PDF, exterior views viewed, incl. looking SW at red north gable front with MIDLAND signs). 1906 C&NW Standard Combination Station, moved 1975, oriented N-S fronting Main St north; two-story station volume + one-story freight volume, gable roofs corrugated metal, brick chimney back third of station ridge, 4/4 windows, west three-sided bay, freight sliding diagonal-board doors E/S/W, west shed dormer.

## Match decision

Top candidate accepted: point-in-footprint, score 90.0, westernmost museum building as nomination requires; candidate east is another museum building and candidate west is the modern West Central Electric building named in Section 7. Outline 9.3x23.6 m vs documented 24x72 ft (7.3x21.9 m), so oversize ML envelope; model centred in it. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point. Candidate score 90.0, distance 0.0 m, area 213 m2, evidence ['point-in-footprint', 'dist 0.0m'].

## Stages

1 Massing: principal volumes/roofs inside the footprint envelope. 2 Openings/features: documented doors/windows and identity features. 3 Materials/refinement: foundation/trim/sign bands and palette. Form: Red two-story north station (eave 5.0, ridge 6.1 m = documented 20 ft) + lower south freight volume, west bay, chimney, sign bands.

## Gaps / unmodelled

Footprint oversize vs documented dimensions; station/freight split inferred from photos; sign lettering not modelled.

## Judge (2026-12-31, independent, agent 8ee955c5-1ec5-4088-a2d0-be4f69180e1d)

Scores massing/roof 3.0, openings/bays 4.0, features 3.5, materials 3.0, footprint fit 2.5; mean 3.20; verdict **HELD**. Largest discrepancy: Model is 9.0x23.4 m vs documented 7.3x21.9 m, so at the documented 6.1 m ridge the roof pitch is far too shallow vs photos and the oversize footprint is filled rather than the documented building centred in it; freight sliding doors and sign bands render black, whereas photos show red diagonal-board doors and light Midland signs. Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31)

5 Fix round: documented-size rebuild centred in envelope (eave 4.5, ridge 6.1), red diagonal-board freight doors, light sign boards with dark lettering band, three-sided bay with narrow side windows, shed dormer, east ladder fire escape. Held pending re-judge; stage-3 scores above unchanged, no new scores.

## Stage 5 re-judge (2026-12-31, independent, agent 4fae2dca-29c0-4802-b48f-d00a88e1c521)

Scores massing/roof 4.0, openings/bays 4.0, features 3.5, materials 3.5, footprint fit 2.5; mean 3.50 (stage 3 mean 3.20); verdict **HELD**, publishable false. Build verified: no-arg sculpt.py exit 0, candidate sha256 == rounds/stage-5.gltf. Largest discrepancy: Footprint fit remains the blocker: documented-size model is centred by inference in the oversize 9.3x23.6 m envelope, so placement is unverified and footprint fit is not raised on geometry alone. Sign boards are also inverted vs photos (light board/dark band modelled; photos show dark board/light lettering). Full review + fixes in JUDGE.md.

