---
nrhp_ref: '80003319'
nrhp_refs_all:
- '80003319'
name: First National Bank, Vaupel Store and Oregon Hotel Buildings
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 15 S. Pioneer St. and 70 E. Main St.
gers_id: 599c8ac6-5463-4a51-a1c2-7a6460da2a9d
status: finished
publishable: true
held_reason: null
lon: -122.71425031999999
lat: 42.196548459999995
eave_height_m: 9.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003319
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.6/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/jackson/models-by-gers/599c8ac6-5463-4a51-a1c2-7a6460da2a9d.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71425031999999
  lat: 42.196548459999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000005000000cce8ec09b7ad5ec0c394ede8241945406f62ed94b3ad5ec0782634492c194540031c8c22b5ad5ec0305a91e22d19454060a28b97b8ad5ec07bc84a8226194540cce8ec09b7ad5ec0c394ede824194540
  bbox:
  - -122.7143916
  - 42.1964389
  - -122.7140858
  - 42.1967128
  index_anchor_offset_m: 3.18
---

# 80003319 — First National Bank, Vaupel Store and Oregon Hotel Buildings

15 S. Pioneer St. and 70 E. Main St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `599c8ac6-5463-4a51-a1c2-7a6460da2a9d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Bank polygon depth oversize vs 30ft
- No signage lettering

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.6/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS 599c8ac6-5463-4a51-a1c2-7a6460da2a9d (all modelled GERS ['599c8ac6-5463-4a51-a1c2-7a6460da2a9d', '4a1e24e5-c95e-448f-8f69-67d10bf2fca1']) assumptive, old GERS 599c8ac6-5463-4a51-a1c2-7a6460da2a9d
Rejection/reassignment/lobe evidence:
- PAIR old 599c8ac6 named First National Bank + 4a1e24e5 named Vaupel Store/Oregon Hotel 510m2 16.7x30.5m
- Single-polygon held reason resolved by modelling both contributing buildings; GERS=bank, Vaupel GERS in metadata

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003319.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003319.pdf (cache conflation/oregon-jackson-marion/cache/80003319-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: Bank 60x30ft buff brick granite base + Vaupel/Oregon Hotel 56x100ft plate-glass casements pilasters

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3.5 openingsBays=4 features=3.5 materials=3.5 footprintFit=3.5 mean=3.6. Footprint-fit >=2.5 required to publish.

### Gaps
- Bank polygon depth oversize vs 30ft
- No signage lettering

Result: finished models/oregon/jackson/models-by-gers/599c8ac6-5463-4a51-a1c2-7a6460da2a9d.gltf bytes=100565 sha256=b6d360aa353611dba83ebc81af1fa9438a4a519ef56da3b1da7a7b3c58c2a59f
