---
nrhp_ref: '98000445'
name: Drees Brothers General Merchandise
state: south-dakota
county: Dewey
city: Timber Lake
address: 812 Main St.
gers_id: 5d09e7ec-6f1b-4cd2-8d6e-8dcf20fb3031
status: held
held_reason: "held: placement in merged L footprint inferred (footprint 2.0)"
footprint_problem: merged
lon: -101.07347578333334
lat: 45.42974230000001
eave_height_m: 4.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000445.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000445.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000445
sculpt: sculpt.py
anchor:
  lon: -101.07347578333334
  lat: 45.42974230000001
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json candidate 0)
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000007000000b7483547b14459c0c4995fcd01b746405829f345b14459c009f2fd1e06b74640cca0359ab74459c02134cc1a06b74640cca0359ab74459c055c2137afdb64640f8be5d9bb24459c001c4b876fdb64640ce3fb099b24459c0585936ce01b74640b7483547b14459c0c4995fcd01b74640
  bbox:
  - -101.0737062
  - 45.4296101
  - -101.0733199
  - 45.4298743
quality:
  verdict: HELD
  score: 3.00
  footprint_fit: 2.0
  massing_roof: 3.0
  openings_bays: 3.5
  features: 3.0
  materials: 3.5
  held_reason: "held: placement in merged L footprint inferred (footprint 2.0)"
  review_status: independent re-judge 63b41638-e068-42b4-99e4-042eba3ff1fd 2026-12-31 (stage 5, see JUDGE.md); stage-3 judge d96617d4-34b4-41bb-b7eb-0d843f071b02
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 98000445 - Drees Brothers General Merchandise

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate hash-verified equal to `rounds/stage-5.gltf`). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary needed. Status: **held pending re-judge after stage-5 fix** (stage-3 HELD, mean 2.80, independent judge 2026-12-31, see JUDGE.md), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched (8-p. Photos PDF viewed: west false front 'COUNTRY MARKET', pilasters, plate windows; north side long tin gable roof + brick chimney). Section 7: east side of Main, three 25-ft lots, north 24x40 ft 1910 + south half c.1920, pressed metal, false front/cornice/pilasters, gable+slope roofs. PDFs cache-first in the shared South Dakota NPS cache (`98000445-Text.pdf`, `98000445-Photos.pdf`, extracted text + rendered photo pages viewed 2026-12-31).

## Match decision / footprintProblem evidence

Top candidate 5d09e7ec v4 accepted as location (point-in-footprint, score 90) but 792 m2 L-outline is merged/too-big for the store (neighbours/rear additions); documented store modelled in west/central part, garage hint north-rear. No duplicate GERS. Anchor vertex-mean (skewed by L), unverified. footprintProblem (single value): `merged`.

## Stages

1 massing: store block, north gable + south slope tin roofs, stepped false front. 2 identity: plate windows, doors, pilasters, chimney, garage. 3 refinement: foundation, cornice/dentils, sign-transom band.

## Palette / heights

Pale pressed-metal 'cut stone', galvanized tin roof, dark storefront. Heights photo-estimated: eave 4.6 m, false front 5.9-6.2 m, ridge 6.0 m.

## Gaps / unmodelled

Store width/depth split inside merged footprint inferred (three lots, photo proportions); rear dormer/cooler additions not modelled in detail.

## Judge (2026-12-31, independent, agent d96617d4-34b4-41bb-b7eb-0d843f071b02)

Scores massing/roof 3.0, openings/bays 2.5, features 3.0, materials 3.5, footprint fit 2.0; mean 2.80; verdict **HELD**. Largest discrepancy: Footprint/size: the store is inferred inside a merged 30x29 m / 792 m2 L outline, modelled 15 m wide x 25 m deep, while Section 7 says it occupies most of three 25-ft lots (facade frontage approaching ~23 m) with the 1910 north half 24x40 ft plus south/rear additions. Storefront plate windows render as dense dark grids with the two doors merged at the centre pilaster, not a door + four plate windows each side with transom/sign band above. Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31)

Stage 5 fix (2026-12-31): scale re-derived to a 19.5 m facade (most of three 25-ft lots = 22.9 m frontage) x 19 m depth (40-ft north half + rear addition) inside the merged L outline; storefront rebuilt as door + four plain plate-glass panels each side of the centre pilaster (dense mullion grids removed), small-light transom band, COUNTRY/MARKET sign panels with letter blocks, denticulated cornice, pilaster panel detail; north gable vs south slope junction kept, rear shed dormer and north hipped entry added, garage at east end of north side, invented north windows removed. Footprint/anchor/GERS unchanged; placement in merged outline remains inferred. Rendered NW and compared with NPS photos 1-2 (west facade, west+north). Status held pending independent re-judge; no new scores claimed.

## Stage 5 independent re-judge (2026-12-31, agent 63b41638-e068-42b4-99e4-042eba3ff1fd)

Scores massing/roof 3.0, openings/bays 3.5, features 3.0, materials 3.5, footprint fit 2.0; mean 3.00; verdict **HELD**; status held, publishable false. Held reason: held: placement in merged L footprint inferred (footprint 2.0). Largest discrepancy: Storefront order and scale derivation improved, but placement inside the merged 792 m2 L footprint remains inferred, so footprint fit stays 2.0 and is not raised on geometry alone. Sign letter blocks are illegible dashes, transom/sign bands double up, roof junction and garage read boxy, chimney is oversize/black. Full review, regression/detail pass and fixes in JUDGE.md (stage-5 section). Candidate hash-verified equal to `rounds/stage-5.gltf` (`ead3a62065eea2909560d6306c685578868fbf712159652b0e2f1cbaddbd9ac1`).
