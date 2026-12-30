---
nrhp_ref: '92001328'
nrhp_refs_all:
- '92001328'
name: Peerless Rooms Building
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 243--249 Fourth St.
gers_id: 0d765a37-76d8-4204-8106-0d8515d1e3b9
status: finished
publishable: true
held_reason: null
lon: -122.7077554
lat: 42.19756114
eave_height_m: 7.8
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001328
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.3/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/jackson/models-by-gers/0d765a37-76d8-4204-8106-0d8515d1e3b9.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.7077554
  lat: 42.19756114
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000005000000f05af8b04dad5ec074e6c3584b194540eac836154ead5ec0bdcc0b0b491945404682042049ad5ec0ac3940304719454081b45abb48ad5ec06353f87d49194540f05af8b04dad5ec074e6c3584b194540
  bbox:
  - -122.7078908
  - 42.197485
  - -122.7075642
  - 42.1976119
  index_anchor_offset_m: 2.69
---

# 92001328 — Peerless Rooms Building

243--249 Fourth St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `0d765a37-76d8-4204-8106-0d8515d1e3b9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Length 25.8 vs 19.8m rear addition merged, assumptive lobe

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.3/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS 0d765a37-76d8-4204-8106-0d8515d1e3b9 (all modelled GERS ['0d765a37-76d8-4204-8106-0d8515d1e3b9']) assumptive, old GERS 0d765a37-76d8-4204-8106-0d8515d1e3b9
Rejection/reassignment/lobe evidence:
- LOBE old 0d765a37 named Peerless Hotel contains 243 4th, width 8.1 vs 7.6m
- 4350317d 233/237 and Peerless Restaurant 265 rejected named/address

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001328.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001328.pdf (cache conflation/oregon-jackson-marion/cache/92001328-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: 2st brick commercial 25x65ft flat cornice dual storefront paired arch-top windows

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3.5 openingsBays=4 features=3 materials=3.5 footprintFit=2.5 mean=3.3. Footprint-fit >=2.5 required to publish.

### Gaps
- Length 25.8 vs 19.8m rear addition merged, assumptive lobe

Result: finished models/oregon/jackson/models-by-gers/0d765a37-76d8-4204-8106-0d8515d1e3b9.gltf bytes=75179 sha256=4306575a046d4d84ce21983cb02a030c25467ea13076165cd5c854a93c8aa6dc
