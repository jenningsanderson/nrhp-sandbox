---
nrhp_ref: '98000203'
nrhp_refs_all:
- '98000203'
name: Ralston, John and Lottie, Cottage
state: oregon
county: Linn
county_slug: linn
city: Lebanon
address: 481 Main St.
gers_id: bdf0c102-bdc3-47ff-a9bb-b3851251ba6a
status: finished
publishable: true
held_reason: null
lon: -122.90672314285715
lat: 44.541143285714284
eave_height_m: 5.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000203.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000203.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000203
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
source_script: pipeline/manual/98000203.py
model_file: models/oregon/linn/models-by-gers/bdf0c102-bdc3-47ff-a9bb-b3851251ba6a.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.90672314285715
  lat: 44.541143285714284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000086cb2a6c06ba5ec0fc7266bb424546403e05c07806ba5ec09545611745454640323d618907ba5ec0f44d9a06454546401afb928d07ba5ec09b02999d454546406c0723f609ba5ec02a8f6e8445454640cb0f5ce509ba5ec0ea0775914245464086cb2a6c06ba5ec0fc7266bb42454640
  bbox:
  - -122.906858
  - 44.541094
  - -122.906642
  - 44.541187
  index_anchor_offset_m: 2.34
---

# 98000203 — Ralston, John and Lottie, Cottage

481 Main St., Lebanon, Linn County, Oregon.

Status **finished**. GERS `bdf0c102-bdc3-47ff-a9bb-b3851251ba6a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000203.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98000203 — Ralston, John and Lottie, Cottage, Lebanon**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/98000203-Text.pdf` + Photos `conflation/oregon/cache/98000203-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Queen Anne/Stick cottage high foundation varied siding octagonal shingles, hip roof three cross gables recessed dormer, kitchen wing chimney, west veranda wrap north turned posts flat roof deck stickwork gables; photos porch cross gables

Model: bespoke script `pipeline/manual/98000203.py`, rooted in Overture footprint 158 m2, GERS `bdf0c102-bdc3-47ff-a9bb-b3851251ba6a`, front outward azimuth 268 deg, eave 5.4 m, total 9.2 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/bdf0c102-bdc3-47ff-a9bb-b3851251ba6a/` (metadata.json + model.gltf only, 113972 bytes, sha256 4fcd951d2d8d6d54…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/98000203-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: false pediment over hip/cross-gable cottage; removed, added cross-gable stickwork panel + flat veranda deck rail. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/bdf0c102-bdc3-47ff-a9bb-b3851251ba6a/` metadata.json + model.gltf only (114403 bytes, sha256 05a44558cced…). No manifest/sculpt-progress updated, no publishing.
