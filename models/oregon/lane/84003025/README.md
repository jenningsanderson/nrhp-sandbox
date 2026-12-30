---
nrhp_ref: '84003025'
nrhp_refs_all:
- '84003025'
name: Mathews, Nelson and Margret, House
state: oregon
county: Lane
county_slug: lane
city: Coburg
address: 231 E. Pearl St.
gers_id: afa6b52b-835c-46eb-8863-58a27e8d3cc2
status: finished
publishable: true
held_reason: null
lon: -123.06501436363637
lat: 44.136890345454546
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003025.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003025.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003025
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/84003025.py
model_file: models/oregon/lane/models-by-gers/afa6b52b-835c-46eb-8863-58a27e8d3cc2.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.06501436363637
  lat: 44.136890345454546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000ea5a7b9f2ac45ec0d96ac5ed861146402c1cf79c2ac45ec06a1db00683114640e5304e3228c45ec0bd1b0b0a83114640b090b93228c45ec03a234a7b831146404bcb48bd27c45ec0cfe2207c83114640754af6be27c45ec086b4215a86114640eb634f4c28c45ec0f1f44a59861146408023264d28c45ec03e8c5aab871146408bf61d682ac45ec07f4dd6a887114640f63647672ac45ec06e2a9cee86114640ea5a7b9f2ac45ec0d96ac5ed86114640
  bbox:
  - -123.0651015
  - 44.1368111
  - -123.0649255
  - 44.1369528
  index_anchor_offset_m: 2.38
---

# 84003025 — Mathews, Nelson and Margret, House

231 E. Pearl St., Coburg, Lane County, Oregon.

Status **finished**. GERS `afa6b52b-835c-46eb-8863-58a27e8d3cc2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003025.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003025 — Mathews, Nelson and Margret, House, Coburg**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/84003025-Text.pdf` + Photos `conflation/oregon/cache/84003025-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 2st Colonial/Craftsman L-plan c1905, cross gables cedar shingles flared eaves, two red-brick ridge chimneys, polygonal bay, wrap verandah truncated obelisk posts, clapboard, fronts Pearl north

Model: bespoke script `pipeline/manual/84003025.py`, rooted in Overture footprint 202 m2, GERS `afa6b52b-835c-46eb-8863-58a27e8d3cc2`, front outward azimuth 0 deg, eave 6.4 m, total 9.6 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/afa6b52b-835c-46eb-8863-58a27e8d3cc2/` (metadata.json + model.gltf only, 108670 bytes, sha256 635be5275d36b48f…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/84003025-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: single dormer not in photo (cross gables instead); removed, added flared-eave band + verandah railing emphasis. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/afa6b52b-835c-46eb-8863-58a27e8d3cc2/` metadata.json + model.gltf only (109095 bytes, sha256 ddc3e52e02ac…). No manifest/sculpt-progress updated, no publishing.
