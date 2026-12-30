---
nrhp_ref: '96000993'
nrhp_refs_all:
- '96000993'
name: Liebes, H. and Company, Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 625 Broadway, SW
gers_id: 644de805-74ca-4b60-8afd-50df7db04558
status: finished
publishable: true
held_reason: null
lon: -122.67977556000001
lat: 45.5197115
eave_height_m: 19.0
total_height_m: 20.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000993.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000993.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000993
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
source_script: pipeline/manual/96000993.py
model_file: models/oregon/multnomah/models-by-gers/644de805-74ca-4b60-8afd-50df7db04558.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67977556000001
  lat: 45.5197115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000004e16ad927eab5ec0f7f9394f86c24640f8d15f9e84ab5ec03de2468089c24640c2a15cbf85ab5ec0e57adb4c85c2464018e6a9b37fab5ec03552a51c82c246404e16ad927eab5ec0f7f9394f86c24640
  bbox:
  - -122.6800383
  - 45.5195957
  - -122.6796004
  - 45.5198212
  index_anchor_offset_m: 3.44
---

# 96000993 — Liebes, H. and Company, Building

625 Broadway, SW, Portland, Multnomah County, Oregon.

Status **finished**. GERS `644de805-74ca-4b60-8afd-50df7db04558`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000993.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000993 — Liebes, H. and Company, Building, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/96000993-Text.pdf` + Photos `conflation/oregon/cache/96000993-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 5st Chicago School, cream matte terra-cotta east Broadway facade 50x100ft, three 17ft bays, 2st base storefronts, pilasters, ribbed spandrels, Chicago tripartite windows, elaborate cornice scroll brackets cresting/antefixae; Overture h48.9 rejected

Model: bespoke script `pipeline/manual/96000993.py`, rooted in Overture footprint 469 m2, GERS `644de805-74ca-4b60-8afd-50df7db04558`, front outward azimuth 111 deg, eave 19.0 m, total 20.2 m, 5 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/644de805-74ca-4b60-8afd-50df7db04558/` (metadata.json + model.gltf only, 261234 bytes, sha256 fd1c0f168a802926…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/96000993-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: two cresting rows at different heights floated above parapet; kept single evidenced antefixae row, removed duplicate, added Chicago-window mullion strips on three-bay front. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/644de805-74ca-4b60-8afd-50df7db04558/` metadata.json + model.gltf only (251427 bytes, sha256 989698d2f1a7…). No manifest/sculpt-progress updated, no publishing.
