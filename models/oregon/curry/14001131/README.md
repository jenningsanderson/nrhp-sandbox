---
nrhp_ref: '14001131'
nrhp_refs_all:
- '14001131'
name: Lindberg, Peter John, House
state: oregon
county: Curry
county_slug: curry
city: Port Orford
address: 906 N. Washington St.
gers_id: b8ff197d-529b-4cf4-9300-ed78f0c17344
status: finished
publishable: true
held_reason: null
lon: -124.49565437999999
lat: 42.74603664000001
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001131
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
source_script: pipeline/manual/14001131.py
model_file: models/oregon/curry/models-by-gers/b8ff197d-529b-4cf4-9300-ed78f0c17344.gltf
index: models/oregon/curry/index.yaml
anchor:
  lon: -124.49565437999999
  lat: 42.74603664000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000d20149d8b71f5fc0d6f37f58805f4540422a2048b91f5fc05371885d805f4540a1496249b91f5fc08f47bab07f5f4540d6cf51fdb91f5fc04e863eb37f5f45405f6e4100ba1f5fc00137e6d07d5f4540e37d0ba1b91f5fc0d7b738cf7d5f45400cfdb8a2b91f5fc097862bb17c5f454018c27b58b91f5fc091f7054f7c5f4540e321e758b91f5fc00e19ea0b7c5f454025b8ec6bb81f5fc0bb1a8f087c5f4540fb383f6ab81f5fc02b7414d67c5f45406765fb90b71f5fc0d875b9d27c5f4540dec60b8eb71f5fc066587b8e7e5f45405aa038dbb71f5fc0fb17528f7e5f4540d20149d8b71f5fc0d6f37f58805f4540
  bbox:
  - -124.4957276
  - 42.7459727
  - -124.4955783
  - 42.7461049
  index_anchor_offset_m: 0.22
---

# 14001131 — Lindberg, Peter John, House

906 N. Washington St., Port Orford, Curry County, Oregon.

Status **finished**. GERS `b8ff197d-529b-4cf4-9300-ed78f0c17344`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14001131.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**14001131 — Lindberg, Peter John, House, Port Orford**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/14001131-Text.pdf` with embedded photos (separate Photos PDF absent/stub); exterior photo pages viewed. Section 7 read; exterior photos viewed.

Evidence: Sec7+embedded photos: 1.5st Queen Anne 1892-96, unpainted patterned wood shingles walls+roof, offset cross gables, corner tower conical roof, west elevated porch entry, brick chimney, decorative woodwork

Model: bespoke script `pipeline/manual/14001131.py`, rooted in Overture footprint 137 m2, GERS `b8ff197d-529b-4cf4-9300-ed78f0c17344`, front outward azimuth 271 deg, eave 5.2 m, total 8.6 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/b8ff197d-529b-4cf4-9300-ed78f0c17344/` (metadata.json + model.gltf only, 103882 bytes, sha256 63dc2a12f9131947…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/14001131-Text.pdf`), nomination Text PDF with embedded photos, exterior photo pages viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: corner tower with conical roof (photo landmark) was at far/hidden corner and undersized vs cross-gabled shingle mass; moved/enlarged octagonal tower to visible front corner. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/b8ff197d-529b-4cf4-9300-ed78f0c17344/` metadata.json + model.gltf only (103883 bytes, sha256 ae694daf5eda…). No manifest/sculpt-progress updated, no publishing.
