---
nrhp_ref: '15000331'
nrhp_refs_all:
- '15000331'
name: Madras Army Air Field North Hanger
state: oregon
county: Jefferson
county_slug: jefferson
city: Madras
address: 2028 NW. Berg Dr.
gers_id: b15a412c-40e2-4be5-803a-8dd8aef805bb
status: finished
publishable: true
held_reason: null
lon: -121.14929097692308
lat: 44.66575683846153
eave_height_m: 6.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000331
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
source_script: pipeline/manual/15000331.py
model_file: models/oregon/jefferson/models-by-gers/b15a412c-40e2-4be5-803a-8dd8aef805bb.gltf
index: models/oregon/jefferson/index.yaml
anchor:
  lon: -121.14929097692308
  lat: 44.66575683846153
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000007b713d6590495ec0699725f03d55464003f6871c91495ec0699725f03d5546401b38561891495ec053b4722f305546405d13776190495ec053b4722f305546402773e26190495ec082a8a0473155464071aab5308b495ec0d5a6fb4a315546403c0a21318b495ec0635babe2325546406c7a50508a495ec0f81a82e332554640f51840538a495ec0891865ec3a554640361c3b4d8b495ec0f4588eeb3a554640cbdb114e8b495ec0a5b50eb33c5546407b713d6590495ec052b7b3af3c5546407b713d6590495ec0699725f03d554640
  bbox:
  - -121.1494819
  - 44.665533
  - -121.149067
  - 44.6659527
  index_anchor_offset_m: 2.45
---

# 15000331 — Madras Army Air Field North Hanger

2028 NW. Berg Dr., Madras, Jefferson County, Oregon.

Status **finished**. GERS `b15a412c-40e2-4be5-803a-8dd8aef805bb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000331.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**15000331 — Madras Army Air Field North Hanger, Madras**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/15000331-Text.pdf` with embedded photos (separate Photos PDF absent/stub); exterior photo pages viewed. Section 7 read; exterior photos viewed.

Evidence: Sec7+embedded photos: 1943 B-17 hangar wood frame asbestos siding, bowstring arched standing-seam roof, west two sets five telescoping glazed doors corner pier pockets, N/S vertical window bands, rear projection; photos pale arched hangar glazed west doors

Model: bespoke script `pipeline/manual/15000331.py`, rooted in Overture footprint 1246 m2, GERS `b15a412c-40e2-4be5-803a-8dd8aef805bb`, front outward azimuth 270 deg, eave 6.4 m, total 10.8 m, 1 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/b15a412c-40e2-4be5-803a-8dd8aef805bb/` (metadata.json + model.gltf only, 75737 bytes, sha256 273fcd3cb8a9d99b…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/15000331-Text.pdf`), nomination Text PDF with embedded photos, exterior photo pages viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: chimney on bowstring hangar not evidenced; removed, added corner door-pocket piers + telescoping-door mullions on west glazed front (photo). Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/b15a412c-40e2-4be5-803a-8dd8aef805bb/` metadata.json + model.gltf only (87039 bytes, sha256 a35a6cd5b411…). No manifest/sculpt-progress updated, no publishing.
