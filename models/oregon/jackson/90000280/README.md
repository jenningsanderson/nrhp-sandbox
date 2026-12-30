---
nrhp_ref: '90000280'
nrhp_refs_all:
- '90000280'
name: Tayler--Phipps Building
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 221--225 E. Main St.
gers_id: 39085149-e838-4fff-9ef9-c8add91a3b1e
status: finished
publishable: true
held_reason: null
lon: -122.87192542222222
lat: 42.327044055555554
eave_height_m: 8.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000280
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.7/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/jackson/models-by-gers/39085149-e838-4fff-9ef9-c8add91a3b1e.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87192542222222
  lat: 42.327044055555554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000009000000bb78e4b4ccb75ec03930140bd729454051fc732ccab75ec00e1bc0b6d92945404aa6f919cdb75ec0a5f5b704e0294540a3bdb0ebcdb75ec0e19dd733df294540b43fab27ceb75ec0c91352c8df294540f559af33cfb75ec0411cdab6de2945400d5762f9ceb75ec065de4f32de294540f5faeeb1cfb75ec024377980dd294540bb78e4b4ccb75ec03930140bd7294540
  bbox:
  - -122.8720517
  - 42.3268751
  - -122.8717147
  - 42.327149
  index_anchor_offset_m: 4.48
---

# 90000280 — Tayler--Phipps Building

221--225 E. Main St., Medford, Jackson County, Oregon.

Status **finished**. GERS `39085149-e838-4fff-9ef9-c8add91a3b1e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Depth +2.6m vs text
- Signage not lettered

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.7/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS 39085149-e838-4fff-9ef9-c8add91a3b1e (all modelled GERS ['39085149-e838-4fff-9ef9-c8add91a3b1e']) assumptive, old GERS 9d757716-c4e3-4694-a6a3-7fa1f5266dc0
Rejection/reassignment/lobe evidence:
- SWAP 39085149 contains 221/225 E Main 423m2 15.6x28.5m vs 15.2x25.9m
- Old 9d757716 contains 209/213 rejected; 23fe33d6 215 rejected oversize; 39085149 was Wilkinson held polygon

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000280.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000280.pdf (cache conflation/oregon-jackson-marion/cache/90000280-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: 2st 50x85ft glazed brick pilasters large 2nd windows Carrara-glass storefront awnings

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=4 openingsBays=4 features=3.5 materials=3.5 footprintFit=3.5 mean=3.7. Footprint-fit >=2.5 required to publish.

### Gaps
- Depth +2.6m vs text
- Signage not lettered

Result: finished models/oregon/jackson/models-by-gers/39085149-e838-4fff-9ef9-c8add91a3b1e.gltf bytes=85799 sha256=ead760d563a8c067431bd75867cc42eec4f8a0ec35038ae08ec8afbfa5616c83
