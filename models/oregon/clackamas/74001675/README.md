---
nrhp_ref: '74001675'
nrhp_refs_all:
- '74001675'
name: Dibble, Horace L., House
state: oregon
county: Clackamas
county_slug: clackamas
city: Molalla
address: 616 S. Molalla Ave.
gers_id: 23cf0b21-3dc0-4bcf-828c-2bd3c1dfa194
status: finished
publishable: true
held_reason: null
lon: -122.58002996
lat: 45.14240158
eave_height_m: 5.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001675.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001675.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001675
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.5/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/clackamas/models-by-gers/23cf0b21-3dc0-4bcf-828c-2bd3c1dfa194.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.58002996
  lat: 45.14240158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 010300000001000000050000009770e82d1ea55ec02fe708cf3a9246407896202320a55ec02f2988cb3b924640256717c220a55ec0d1e40753399246404441dfcc1ea55ec0d1a28856389246409770e82d1ea55ec02fe708cf3a924640
  bbox:
  - -122.5801244
  - 45.1423443
  - -122.579967
  - 45.1424498
  index_anchor_offset_m: 1.33
---

# 74001675 — Dibble, Horace L., House

616 S. Molalla Ave., Molalla, Clackamas County, Oregon.

Status **finished**. GERS `23cf0b21-3dc0-4bcf-828c-2bd3c1dfa194`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Gaps

- Address 620 museum vs NRHP 616 adjacent numbering labelled assumptive
- Old GERS packet superseded

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.5/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

County: Clackamas | 616 S. Molalla Ave., Molalla
Match: GERS 23cf0b21-3dc0-4bcf-828c-2bd3c1dfa194 (previous 648ca816-54fd-493d-9399-3be51ccbcd97) distanceM 14.2 areaM2 88.7 12.3x11.7m latest Overture 2026-12-16.0 +1km envelope
Rejection/reassignment/lobe: REASSIGNED: rejected current 648ca816 201m2/25.7m long (contains 616 S Molalla but Dibble places 23.9m outside, VonderAhe library nearer) Accepted 23cf0b21 88.7m2 12.3x11.7m contains 620 S Molalla Ave + Molalla Area Historical Society/Dibble House Museum places inside, NRHP point 14.2m; saltbox scale fits

Evidence: 1859 saltbox 2st E front 1st rear lean-to lapped siding large brick chimney box cornice small porch
Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001675.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001675.pdf (cache conflation/oregon-clackamas-lane-yamhill/cache/74001675-*.pdf, text read, photos viewed; embedded-photo label where applicable)

### Iterations
- render1 bespoke re-sculpt from text/photos rooted in latest footprint/delineated lobe
- render2 same-agent critical judge fix (see script JUDGE r1 comment)

### Critical judge (same-agent, depth 2/2 — NOT independent review)
Scores /5 massingRoof/openingsBays/features/materials/footprintFit: (3.5, 3.5, 3.5, 3.5, 3.5) mean 3.5. Footprint-fit >=2.5 required to publish.

### Gaps
- Address 620 museum vs NRHP 616 adjacent numbering labelled assumptive
- Old GERS packet superseded

Result: finished models/oregon/clackamas/models-by-gers/23cf0b21-3dc0-4bcf-828c-2bd3c1dfa194.gltf bytes=22988 sha256=83e8f383f72f4d276806debda2c8d709a3f1e9d9504752839c33dcf34498593a
