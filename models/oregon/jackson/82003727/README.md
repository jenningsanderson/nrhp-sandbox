---
nrhp_ref: '82003727'
nrhp_refs_all:
- '82003727'
name: Wilkinson-Swem Building
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 217 E. Main St.
gers_id: bed7d04e-f995-4f21-bbad-b3f181c085cd
status: finished
publishable: true
held_reason: null
lon: -122.87194214285715
lat: 42.326914185714294
eave_height_m: 8.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003727.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003727.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003727
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.3/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/jackson/models-by-gers/bed7d04e-f995-4f21-bbad-b3f181c085cd.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87194214285715
  lat: 42.326914185714294
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000007000000082d358cccb75ec045decdaed6294540bb78e4b4ccb75ec03930140bd7294540f5faeeb1cfb75ec024377980dd2945401ebc1bb0d0b75ec024f5f983dc2945402c007ca6cdb75ec09e29cf17d6294540d2b71677cdb75ec09395babfd5294540082d358cccb75ec045decdaed6294540
  bbox:
  - -122.8721123
  - 42.3268356
  - -122.8718596
  - 42.3270722
  index_anchor_offset_m: 5.71
---

# 82003727 — Wilkinson-Swem Building

217 E. Main St., Medford, Jackson County, Oregon.

Status **finished**. GERS `bed7d04e-f995-4f21-bbad-b3f181c085cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Depth 28.1m truncated vs 42.7m text (rear to alley missing)
- Bay simplified

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.3/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS bed7d04e-f995-4f21-bbad-b3f181c085cd (all modelled GERS ['bed7d04e-f995-4f21-bbad-b3f181c085cd']) assumptive, old GERS 39085149-e838-4fff-9ef9-c8add91a3b1e
Rejection/reassignment/lobe evidence:
- SWAP bed7d04e contains 217/219 E Main, 6.0m frontage=20ft exact
- Old 39085149 contains 221/225 reassigned to Tayler-Phipps; 8496d4ff 231 rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003727.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003727.pdf (cache conflation/oregon-jackson-marion/cache/82003727-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: 2st Eastlake brick 20x140ft narrow facade bay window above storefront

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3.5 openingsBays=3.5 features=3.5 materials=3.5 footprintFit=2.5 mean=3.3. Footprint-fit >=2.5 required to publish.

### Gaps
- Depth 28.1m truncated vs 42.7m text (rear to alley missing)
- Bay simplified

Result: finished models/oregon/jackson/models-by-gers/bed7d04e-f995-4f21-bbad-b3f181c085cd.gltf bytes=50703 sha256=3d15c86c74cd34749cc5dea99419ce59ac8eafb835c64dad64e843c97cddd367
