---
nrhp_ref: '87001533'
nrhp_refs_all:
- '87001533'
name: Corvallis Hotel
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 201--211 S.W. Second St.
gers_id: a78c2058-2ddf-4cb7-8472-e8b2a7df9252
status: finished
publishable: true
held_reason: null
lon: -123.26020593333334
lat: 44.56279898333333
eave_height_m: 14.3
total_height_m: 14.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001533.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001533.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001533
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 30.5x24.1m rotated; west 24.1m/6 bays + north 30.5m/8 bays matches text;
    fit good.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001533.py
model_file: models/oregon/benton/models-by-gers/a78c2058-2ddf-4cb7-8472-e8b2a7df9252.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26020593333334
  lat: 44.56279898333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000569e40d8a9d05ec0072e45a8084846400272d3b0a9d05ec07f784c930848464006e6d7c5a3d05ec01b49827005484640b9c49107a2d05ec0fa731b1e0c484640097dfa19a8d05ec0e658de550f484640569e40d8a9d05ec0072e45a808484640
  bbox:
  - -123.2603665
  - 44.562666
  - -123.2598895
  - 44.562968
  index_anchor_offset_m: 6.49
---

# 87001533 — Corvallis Hotel

201--211 S.W. Second St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `a78c2058-2ddf-4cb7-8472-e8b2a7df9252`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001533.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 30.5x24.1m rotated; west 24.1m/6 bays + north 30.5m/8 bays matches text; fit good.

## Gaps

- Modillions/rinceau simplified to bands; awnings/signs not modelled; height from 4 floors

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001533 Corvallis Hotel — manual review (Oregon tranche1 sculpt 3/5)**

Verdict: **publishable**
GERS: a78c2058-2ddf-4cb7-8472-e8b2a7df9252 · Corvallis, Benton County · 201--211 S.W. Second St.
Sources: nomination Text+Photos PDFs fetched cache-first sequentially (2s pauses, no 429) into
`conflation/oregon/cache/87001533-Text.pdf` / `87001533-Photos.pdf`; pdftotext description read;
photo pages pdftoppm-rendered and viewed.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001533.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001533.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/87001533
Script: `pipeline/manual/87001533.py` (bespoke, _oregon_builder footprint-rooted, 90001204 pattern).
Packet: `models/oregon/by-gers/a78c2058-2ddf-4cb7-8472-e8b2a7df9252/metadata.json` + `model.gltf` only. Manifest not edited (coordinator).

Evidence:
- Text: red rug brick, flat roof, cast-stone modillion cornice/frieze, belt cornice, rusticated street piers, shopfronts+mezzanine casements, 6 bays west/8 north upper, basketweave panels
- Photos viewed: NW corner 4-level brick block, stone ground floor shopfronts, regular upper windows, strong cornice

Footprint fit: Footprint 30.5x24.1m rotated; west 24.1m/6 bays + north 30.5m/8 bays matches text; fit good.
Match: confidence high, distance 0.0m, area 758m2, evidence ['NRHP point inside footprint', 'exact Overture address inside/on footprint', 'name similarity 1.00'].

Iterations (2):
Render1 north side only. Render2 AZ162 NW corner: west 6-bay front + north 8-bay side vs photo 2.
Renders: render1, render2 in this directory.
Note: shared render() is painter's-algorithm preview; diagonal roof/wall triangles can
cover openings in PNG that are correctly placed in glTF.

Remaining gaps:
- Modillions/rinceau simplified to bands; awnings/signs not modelled; height from 4 floors

### Independent review (render3)
Reviewer did not sculpt this model. Cache-first: read cached nomination text/description and viewed cached photo sheets + render2 (no new fetch).
Largest discrepancy: bare shopfronts vs awninged street level in NW photo 2. Fix: accent awning slabs over all 6 west + 8 north shopfronts, enlarged corner marquee with trim cap. Render3 viewed (both street faces now read). Verdict unchanged: publishable.
Iterations: 3. Renders: render1, render2, render3. Metadata iterations=3.
