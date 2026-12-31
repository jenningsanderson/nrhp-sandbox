---
nrhp_ref: '03000909'
name: Rialto Theatre
state: arizona
county: pima
city: Tucson
address: 318 E. Congress St.
gers_id: 33dc8423-299c-4704-b343-8cdf77d09439
overture_version: 3
status: held
held_reason: 'identity_held: shared merged GERS with 03000908, no separate theatre footprint; NRHP point offset ~186m north; stage-5 fix awaiting re-judge'
lon: -110.96665175
lat: 32.22180898
eave_height_m: 12.5
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000909.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000909.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000909
sculpt: sculpt.py
anchor:
  lon: -110.96665175
  lat: 32.22180898
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c00000084e9c59adbbd5bc0f3c6eea76b1c4040d311c0cde2bd5bc0f3e093f36a1c4040cedebeb3e2bd5bc05783e629611c404093b8d8fedfbd5bc00a8a7a1c611c404052f75c01e0bd5bc0e445cb26651c404053454ce4ddbd5bc014ca671e651c40403b037ee8ddbd5bc0108f6912611c4040a1890b9bdcbd5bc06992b30b611c4040302dea93dcbd5bc01f0d4c135b1c4040cd2ececed8bd5bc060a0b5ec5a1c404055fbcff5d8bd5bc0e1e533ea6b1c404084e9c59adbbd5bc0f3c6eea76b1c4040
  bbox:
  - -110.966968
  - 32.2215248
  - -110.9663579
  - 32.2220433
publishable: false
footprint_problem: merged
---

# 03000909 — Rialto Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1920 Rialto Theatre: segmental-arched ornamental plaster lobby opening (second bay from east) in Rialto Building Congress facade, recessed foyer/ticket booth, massive auditorium behind (over 8,000 sq ft plan) of reinforced-concrete frame with seven vertical columns/horizontal spandrels and hollow clay-tile panels on east facade, bowstring-like steel trusses, concrete-capped roof; marquees/vertical signs missing at nomination. Section 7 read; Photos PDF fetched, text-led.

## Match decision

Chosen GERS `33dc8423-299c-4704-b343-8cdf77d09439` v3, score 25.0, dist 186.3 m,
area 2251.6 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Rialto Building'.
identity via shared merged complex: same named 'Rialto Building' GERS as 03000908, 186.3m from offset NRHP point, area 2252.1m2; theatre is the auditorium component of that complex, modelled as tall south-east block + lobby bay, distinct from 03000908 commercial U. identity_held: NRHP point offset ~186m north; GERS shared/merged with Rialto Building 03000908, no separate theatre footprint in candidates.
Anchor = footprint ring vertex-mean (-110.96665175, 32.22180898), never the NRHP point
(-110.96742977799994, 32.22365302900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 50×42 m on footprint axes
   (u at 0°), roof/tower/porch massing per nomination (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows on modelled walls per Section 7;
   defining porch/arcade/tower/parapet/marquee/ramada/balcony features as documented.
3. Refinement: bands/cornices, columns, rails, steps and documented signage bands
   (lettering not modelled); no unevidenced chimneys/dormers.

Palette wall [0.8, 0.72, 0.6, 1], roof [0.42, 0.4, 0.38, 1], accent [0.55, 0.3, 0.22, 1], texture stucco —
chosen to read as documented material, not generic tan. Heights eave 12.5 m /
total 13.6 m from nomination stories/dimensions and proportion.
Gaps/inference: unseen elevations follow documented rhythm; merged/oversize
footprints shrunk to documented dimensions centred in footprint where noted.
Mapillary not used — NPS text (and photos where digitized) were the evidence base;
photo-render limits are stated in Evidence above.

## Stage 5 fix round (az7-0)

5. Stage 5 fix (judge 3/2/3/3/2=2.60 HELD): invented two-tier auditorium windows deleted entirely; east and south walls are now the documented reinforced-concrete frame -- seven trim columns, ground/mid/top spandrels -- with proud hollow clay-tile panel infill between, no openings. Lobby arch enlarged (4.8 m), ticket booth with dark glass, thick marquee canopy on posts with dark fascia, and the historic vertical sign blade beside the entry (marquee/sign missing at nomination, shown as 1920 historic features per judge priority; lettering not modelled). Roof is a segmented bowstring profile instead of a plain shed slab. Accent darkened to dark glass. Regression vs stage 3: complexity-without-evidence openings removed, tall auditorium + lobby massing kept; footprint fit remains merged-GERS limited. Palette wall warm clay/concrete, roof concrete grey, accent dark glass/sign, trim concrete frame/plaster.
