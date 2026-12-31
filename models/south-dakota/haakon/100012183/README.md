---
nrhp_ref: '100012183'
name: Stroppel Hotel and Hot Mineral Baths
state: south-dakota
county: Haakon
city: Midland
address: 602 Main Street
gers_id: 25094444-f1ea-4bd9-b95b-5badc2f92994
status: held
held_reason: "held: stage-5 mean 3.40 below 3.5 pass bar; faux-brick materials flat/saturated, rear subdivision inside merged envelope inferred"
footprint_problem: merged
lon: -101.1540469
lat: 44.07079705
eave_height_m: 7.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012183.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012183.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012183
sculpt: sculpt.py
anchor:
  lon: -101.1540469
  lat: 44.07079705
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json top candidate)
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000096fb2eb6da4959c049de944d14094640f43faf2edd4959c0fce4284014094640a12a4b19dd4959c0f488d1730b094640ae26f49fda4959c042823d810b09464096fb2eb6da4959c049de944d14094640
  bbox: [-101.1541249, 44.070662, -101.1539688, 44.0709321]
quality:
  verdict: HELD
  score: 3.40
  footprint_fit: 3.0
  massing_roof: 3.5
  openings_bays: 4.0
  features: 3.5
  materials: 3.0
  held_reason: "held: stage-5 mean 3.40 below 3.5 pass bar; faux-brick materials flat/saturated, rear subdivision inside merged envelope inferred"
  review_status: independent re-judge 4fae2dca-29c0-4802-b48f-d00a88e1c521 2026-12-31 (stage 5, see JUDGE.md); stage-3 judge 8ee955c5-1ec5-4088-a2d0-be4f69180e1d
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 100012183 - Stroppel Hotel and Hot Mineral Baths

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` = stage 3; `rounds/stage-{1,2,3}.gltf` saved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, azimuth 135) and visually compared with nomination photos/text. No generic generator, no photo textures. Status: **held** (HELD, mean 2.90, independent judge 2026-12-31, see JUDGE.md), publishable false.

## Evidence

NPS Text+Photos PDFs NOT DIGITIZED (placeholder). Substitute: South Dakota state nomination PDF (Final June 2025, boardsandcommissions.sd.gov) cached as 100012183-SD-nomination.pdf; Section 7 read, exterior photos 1/5/14/15 viewed. Mapillary search 300 m: no panoramas. Gable-front wood-frame 2.5-story hotel (1905, moved 1907), smaller cross-gabled + shed rear additions, 1940 east shed lean-to plunge baths, Masonite S/W, faux-brick asphalt shingle N/E, metal roof, south storefront pent roof + enclosed second-floor porch, gabled south dormer, hipped dormers W/E, HOTEL/STROPPEL INN signs.

## Match decision

Top candidate accepted: point-in-footprint, score 113.5, OSM name "Stroppel Hotel and Mineral Baths" (name-sim 0.94), 12.5x29.9 m N-S rectangle on north side of Main St. Rectangle merges main hotel, 1940 east bath lean-to, rear cross-gabled/shed additions into one envelope; volumes subdivided inside it per nomination/aerial photo key map. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point. Candidate score 113.5, distance 0.0 m, area 361 m2, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.94 'Stroppel Hotel and Mineral Baths'"].

## Stages

1 Massing: principal volumes/roofs inside the footprint envelope. 2 Openings/features: documented doors/windows and identity features. 3 Materials/refinement: foundation/trim/sign bands and palette. Form: White 2.5-story gable-front main block (eave 7.2, ridge 9.8 m), south storefront/enclosed porch, east one-story bath lean-to, rear cross-gable, dormers, sign bands.

## Gaps / unmodelled

NPS PDFs not digitized; substitute state nomination used. Addition split inside merged rectangle inferred from text/aerial; heights photo-estimated (Overture height 4.28 m is not the 2.5-story ridge).

## Judge (2026-12-31, independent, agent 8ee955c5-1ec5-4088-a2d0-be4f69180e1d)

Scores massing/roof 3.0, openings/bays 3.0, features 3.0, materials 2.5, footprint fit 3.0; mean 2.90; verdict **HELD**. Largest discrepancy: Rear addition is modelled as a full-width (12.1 m) 5.8 m cross-gabled block filling the merged rectangle, contradicting 'smaller' rear additions and swallowing the east elevation (only 4 of 8 documented second-floor east windows, on the rear block); all walls render uniform white, losing the documented Masonite vs faux-brick N/E split. Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31)

5 Fix round: smaller stepped rear additions, restored east elevation (5 first + 8 second), faux-brick accent N/E vs Masonite S/W, hipped side dormers, light sign boards, foundations clipped to volumes. Held pending re-judge; stage-3 scores unchanged.

## Stage 5 re-judge (2026-12-31, independent, agent 4fae2dca-29c0-4802-b48f-d00a88e1c521)

Scores massing/roof 3.5, openings/bays 4.0, features 3.5, materials 3.0, footprint fit 3.0; mean 3.40 (stage 3 mean 2.90); verdict **HELD**, publishable false. Build verified: no-arg sculpt.py exit 0, candidate sha256 == rounds/stage-5.gltf. Largest discrepancy: Materials still flatten the building: faux-brick N/E is a uniform saturated brown overlay with no shingle/brick texture or tonal variation, and sign lettering is only a dark band on a light board. Rear-addition subdivision inside the merged rectangle remains inferred, capping footprint fit at 3.0. Full review + fixes in JUDGE.md.

