---
nrhp_ref: '85000294'
nrhp_refs_all:
- '85000294'
name: Monastery of the Precious Blood
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1208 SE 76th
gers_id: 159bf39e-8b1d-4c33-a663-b7a8f81ed91b
status: finished
publishable: true
held_reason: null
lon: -122.5847005
lat: 45.5140881
eave_height_m: 10.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000294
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
source_script: pipeline/manual/85000294.py
model_file: models/oregon/multnomah/models-by-gers/159bf39e-8b1d-4c33-a663-b7a8f81ed91b.gltf
index: models/oregon/multnomah/index.yaml
---

# 85000294 — Monastery of the Precious Blood

1208 SE 76th, Portland, Multnomah County, Oregon.

Status **finished**. GERS `159bf39e-8b1d-4c33-a663-b7a8f81ed91b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000294.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000294 — Monastery of the Precious Blood, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/85000294-Text.pdf` + Photos `conflation/oregon/cache/85000294-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Spanish Colonial Revival 1923 E-plan central chapel projecting west, stucco, low hip red tin tile exposed rafter ends, cupola gilded cross, symmetrical sash, huge arched chapel window + arcades in photo

Model: bespoke script `pipeline/manual/85000294.py`, rooted in Overture footprint 1324 m2, GERS `159bf39e-8b1d-4c33-a663-b7a8f81ed91b`, front outward azimuth 269 deg, eave 10.2 m, total 13.0 m, 3 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/159bf39e-8b1d-4c33-a663-b7a8f81ed91b/` (metadata.json + model.gltf only, 978073 bytes, sha256 f7b76deb11ac0beb…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/85000294-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: duplicated chapel arch panel + pediment layered over projecting west chapel, cupola tiny; removed duplicate panel/pediment, enlarged cupola/cross, single tall arched chapel window. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/159bf39e-8b1d-4c33-a663-b7a8f81ed91b/` metadata.json + model.gltf only (977774 bytes, sha256 a47594b25ac2…). No manifest/sculpt-progress updated, no publishing.
