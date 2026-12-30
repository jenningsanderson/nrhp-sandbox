---
nrhp_ref: '87001491'
nrhp_refs_all:
- '87001491'
name: East Portland Branch, Public Library of Multnomah County
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1110 S.E. Alder
gers_id: 54b2036f-2b32-44b1-9d31-9e312149b9c7
status: finished
publishable: true
held_reason: null
lon: -122.65435455714285
lat: 45.517710171428575
eave_height_m: 8.7
total_height_m: 12.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001491.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001491.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001491
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 27.6x23.9m with central north entry bump; Overture height 11.4m vs modelled
    hip 11.35m. Fit good.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001491.py
model_file: models/oregon/multnomah/models-by-gers/54b2036f-2b32-44b1-9d31-9e312149b9c7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65435455714285
  lat: 45.517710171428575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000e0000009192c3cce3a95ec019726c3d43c2464068b7f182e3a95ec0eff2be3b43c24640567a127de3a95ec07ae2395b40c24640cfbc1c76dfa95ec05c9b7c6940c2464011e0f42edea95ec0af99d76c40c24640f99d2633dea95ec0191648f542c2464077d61302dea95ec0d854ccf742c246405f944506dea95ec03bf4273b47c24640a5c7a5e0dfa95ec0d6b8ed3147c2464005e7e7e1dfa95ec0c4d7327447c24640694afc9be1a95ec02f185c7347c24640d48a259be1a95ec011757a3947c246404ab54fc7e3a95ec0ac39403047c246409192c3cce3a95ec019726c3d43c24640
  bbox:
  - -122.6545288
  - 45.517589
  - -122.6541753
  - 45.5178056
  index_anchor_offset_m: 2.99
---

# 87001491 — East Portland Branch, Public Library of Multnomah County

1110 S.E. Alder, Portland, Multnomah County, Oregon.

Status **finished**. GERS `54b2036f-2b32-44b1-9d31-9e312149b9c7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001491.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 27.6x23.9m with central north entry bump; Overture height 11.4m vs modelled hip 11.35m. Fit good.

## Gaps

- Corbel arcades/flower-box relief simplified; roof colour green tile per text (metal replacement noted)

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001491 East Portland Branch, Public Library of Multnomah County — manual review (Oregon tranche1 sculpt 3/5)**

Verdict: **publishable**
GERS: 54b2036f-2b32-44b1-9d31-9e312149b9c7 · Portland, Multnomah County · 1110 S.E. Alder
Sources: nomination Text+Photos PDFs fetched cache-first sequentially (2s pauses, no 429) into
`conflation/oregon/cache/87001491-Text.pdf` / `87001491-Photos.pdf`; pdftotext description read;
photo pages pdftoppm-rendered and viewed.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001491.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001491.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/87001491
Script: `pipeline/manual/87001491.py` (bespoke, _oregon_builder footprint-rooted, 90001204 pattern).
Packet: `models/oregon/by-gers/54b2036f-2b32-44b1-9d31-9e312149b9c7/metadata.json` + `model.gltf` only. Manifest not edited (coordinator).

Evidence:
- Text: brick low hip tile roof, north portico pediment parapet + terra entry, elongated windows flower boxes, terra belt cornice, lookout rafters, gabled chimneys, north + 3-part south volumes
- Photos viewed: north entry stairs/terra surround, 2-story brick, hip roof, tall chimney, west windows

Footprint fit: Footprint 27.6x23.9m with central north entry bump; Overture height 11.4m vs modelled hip 11.35m. Fit good.
Match: confidence high, distance 0.0m, area 622m2, evidence ['NRHP point inside footprint', 'exact Overture address inside/on footprint'].

Iterations (2):
Render1 north entry/hip vs photo. Render2 lower north windows added flanking entry.
Renders: render1, render2 in this directory.
Note: shared render() is painter's-algorithm preview; diagonal roof/wall triangles can
cover openings in PNG that are correctly placed in glTF.

Remaining gaps:
- Corbel arcades/flower-box relief simplified; roof colour green tile per text (metal replacement noted)

### Independent review (render3)
Reviewer did not sculpt this model. Cache-first: read cached nomination text/description and viewed cached photo sheets + render2 (no new fetch).
Largest discrepancy: blank red entry projection with small door vs terra-cotta entry surround/stairs in north photo 1. Fix: terra accent surround, larger arched door, arched window above entry, corbel/trim band under pediment, chimney cap brick not accent. Render3 viewed. Verdict unchanged: publishable.
Iterations: 3. Renders: render1, render2, render3. Metadata iterations=3.
