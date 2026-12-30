---
nrhp_ref: '96000172'
nrhp_refs_all:
- '96000172'
name: Medford Central Firehall
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 110 E. Sixth St.
gers_id: 8ad64b3f-39c6-4cc5-8651-d1b766a93d41
status: finished
publishable: true
held_reason: null
lon: -122.87337504
lat: 42.327408059999996
eave_height_m: 8.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000172
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.8/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/jackson/models-by-gers/8ad64b3f-39c6-4cc5-8651-d1b766a93d41.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87337504
  lat: 42.327408059999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000005000000440c8519e4b75ec046387705ec294540ac962a07e9b75ec0bf0af0dde62945408af4914ae7b75ec092da7a3ce3294540ebc9575de2b75ec018080264e8294540440c8519e4b75ec046387705ec294540
  bbox:
  - -122.8735979
  - 42.3272472
  - -122.8731912
  - 42.3275153
  index_anchor_offset_m: 3.37
---

# 96000172 — Medford Central Firehall

110 E. Sixth St., Medford, Jackson County, Oregon.

Status **finished**. GERS `8ad64b3f-39c6-4cc5-8651-d1b766a93d41`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Address renumbering assumptive
- Tower cap simplified

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.8/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS 8ad64b3f-39c6-4cc5-8651-d1b766a93d41 (all modelled GERS ['8ad64b3f-39c6-4cc5-8651-d1b766a93d41']) assumptive, old GERS 6d56009e-f9d6-4374-8324-485fb4a86556
Rejection/reassignment/lobe evidence:
- REASSIGNED 8ad64b3f 457m2 15.1x30.4m =50x100ft exact, 121 E 6th sequence for 110 E Sixth
- Old 6d56009e Portal Brewing 1030m2 rejected; Woolworth Building rejected named

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000172.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000172.pdf (cache conflation/oregon-jackson-marion/cache/96000172-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: 2st brick 50x100ft corbeled corner tower stringcourse apparatus doors arched upper windows

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=4 openingsBays=4 features=3.5 materials=3.5 footprintFit=4 mean=3.8. Footprint-fit >=2.5 required to publish.

### Gaps
- Address renumbering assumptive
- Tower cap simplified

Result: finished models/oregon/jackson/models-by-gers/8ad64b3f-39c6-4cc5-8651-d1b766a93d41.gltf bytes=102846 sha256=4ea6bce010b764c36d692f2bce7585b00130c3478d46d1dc4ff86f0447bfa3d5
