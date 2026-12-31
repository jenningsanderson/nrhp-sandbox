---
nrhp_ref: '95001427'
name: Wilson House
state: vermont
county: Bennington
city: East Dorset
address: Jct. of Village St. and Mad Tom Rd., Town of Dorset
gers_id: de9d0d88-6fc1-4387-a7cf-96b97aa43283
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Wrap porch on west/north/south,
  continuous shed dormers with window strips on both slopes, corner pilasters/entablature and wall-material
  barn address the stage-3 porch/dormer discrepancy; still held because the merged main/ell/barn/chicken-coop
  footprint yields a long largely blank ell/barn slab dominating the render, main-block 8x3-bay fenestration
  is sparse, and white clapboard colour remains undocumented.
lon: -73.00879758157895
lat: 43.239503326315784
eave_height_m: 7.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001427.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001427.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001427
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Wrap porch on
    west/north/south, continuous shed dormers with window strips on both slopes, corner pilasters/entablature
    and wall-material barn address the stage-3 porch/dormer discrepancy; still held because the merged
    main/ell/barn/chicken-coop footprint yields a long largely blank ell/barn slab dominating the render,
    main-block 8x3-bay fenestration is sparse, and white clapboard colour remains undocumented.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
footprint_problem: footprint merges main block, ell, barn and chicken coop
sculpt: sculpt.py
anchor:
  lon: -73.00879758157895
  lat: 43.239503326315784
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000027000000fb905ca38a4052c0ab1b391ca79e45404e78ae948a4052c0c24362cca79e4540d128b8b38a4052c03fc16ad1a79e45408f7e45c88a4052c092bfc5d4a79e4540169bfb508e4052c009f02774a89e454088c90a348e4052c05c8c26bca99e4540bd699f338e4052c09748b3c3a99e45409f7e068a8e4052c00ec1ccd2a99e4540dbc4c9fd8e4052c09776c5e7a99e454034524a638f4052c0cd2d63f9a99e454016acccef8f4052c03ea18d12aa9e4540fec5223c904052c08b9af91faa9e45405193cfe1904052c0798b2c3eaa9e4540154a7034914052c05b446f4caa9e45408c7ad2d3914052c020b6f468aa9e4540dfbd480d924052c01ab10573aa9e4540c761d5c5924052c05ba09394aa9e454073918ce6924052c0d81d9c99aa9e45408558a258934052c061d394aeaa9e4540ea93dc61934052c00e4b033faa9e45409db17966934052c002e5000baa9e45400e25a47f934052c0dffab0dea89e45408ba2ac84934052c045dac69fa89e45406756009d934052c0b0aa5e7ea79e454043f34aa3934052c01c8f6335a79e4540c0875cba934052c0815a0c1ea69e454031e47dc1934052c0f34300cba59e45408bfed0cc934052c02e484442a59e4540ea1d13ce934052c0760eaf35a59e4540ae4a7db4934052c0f990a630a59e45407af8d797914052c0b24005d1a49e454098118365914052c0ec0ac73da79e45407b606cc68e4052c0874556c8a69e4540a50d2cec8e4052c094275a03a59e45406011b2e28a4052c07cff3053a49e4540a1d22de08a4052c07cff3053a49e4540dd77b1d58a4052c088c157cfa49e45402a2c02ad8a4052c02e14faaaa69e4540fb905ca38a4052c0ab1b391ca79e4540
  bbox:
  - -73.0090213
  - 43.2393898
  - -73.0084583
  - 43.2395838
publishable: false
---

# 95001427 — Wilson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 261b52eea612f2db86c5cdec9936b268), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- Greek Revival hotel: main block, rear east ell and connected former barn, all 2.5-story post-and-beam clapboard gable-roofed; main block eaves-front 8x3 bays (Sec.7).
- Continuous shed dormers both main roof slopes, multi-bay porch wrapping west/north/south facades, two entrances with sidelights/transom, 6/6 sash, corner pilasters/entablature; barn stone chimney north.

## Match decision

matched score 90, point-in-footprint; Overture name 'Dorset Town Hall' is current use. Footprint problem: footprint merges main block, ell, barn and chicken coop.
Anchor = footprint ring vertex-mean (-73.00879758157895, 43.239503326315784), never the NRHP point.
Eave 7.2m, total 9.8m; Overture height 9.2.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3.5,
openings_bays 3.0, features 2.5, materials_color 2.5,
footprint_fit 3.0). Largest discrepancy: Porch runs on one facade only instead of wrapping west/north/south, continuous shed dormers on both slopes become three gable dormers on one slope, and dark green-grey clapboard is not documented; footprint merges ell/barn/chicken coop.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Porch wrapped around the two side facades as well as the front (west/north/south), three gable dormers on one slope replaced/supplemented by continuous shed dormers with window strips on both main roof slopes, corner pilasters and entablature added, barn mass put in wall material, and the undocumented dark green-grey clapboard changed to white clapboard (colour still not documented in the nomination and flagged).

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 261b52eea612f2db86c5cdec9936b268). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
