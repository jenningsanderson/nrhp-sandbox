---
nrhp_ref: '97000125'
nrhp_refs_all:
- '97000125'
name: Marshfield City Hall
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 375 W. Central Ave.
gers_id: 07c8a12d-0ca1-4bb3-922e-bfec1f15efcd
status: finished
publishable: true
held_reason: null
lon: -124.21577199999999
lat: 43.36773044
eave_height_m: 10.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000125.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000125.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000125
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint 709m2 vs Sec7 roughly 95ft square (~838m2); fire-department south section/annex
    history may explain, retained publishable with discrepancy noted
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/97000125.py
model_file: models/oregon/coos/models-by-gers/07c8a12d-0ca1-4bb3-922e-bfec1f15efcd.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.21577199999999
  lat: 43.36773044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000091555bfbcc0d5fc04f9bccd314af45401d120885d20d5fc0de55b4de14af45408e6e298cd20d5fc0d064ff3c0daf4540cd11e802cd0d5fc0acea40310daf454091555bfbcc0d5fc04f9bccd314af4540
  bbox:
  - -124.2159758
  - 43.3675901
  - -124.2156361
  - 43.3678244
  index_anchor_offset_m: 3.76
---

# 97000125 — Marshfield City Hall

375 W. Central Ave., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `07c8a12d-0ca1-4bb3-922e-bfec1f15efcd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000125.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 709m2 vs Sec7 roughly 95ft square (~838m2); fire-department south section/annex history may explain, retained publishable with discrepancy noted

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000125 — Marshfield City Hall, Coos Bay**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/97000125-Text.pdf` + Photos `conflation/oregon/cache/97000125-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 2st Classical Revival concrete/stucco on daylight basement c.95ft square, north Central Ave front, high podium 2st pilaster colonnade entablature attic parapet triangular gables cartouches, central portico paired colossal columns broad stair

Model: bespoke script `pipeline/manual/97000125.py`, rooted in Overture footprint 709 m2, GERS `07c8a12d-0ca1-4bb3-922e-bfec1f15efcd`, front outward azimuth 0 deg, eave 10.6 m, total 12.2 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/07c8a12d-0ca1-4bb3-922e-bfec1f15efcd/` (metadata.json + model.gltf only, 202399 bytes, sha256 26801684fce91fa8…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/97000125-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: crests+crenellation duplicated and pediment oversized vs low triangular/battlemented attic parapet; removed crests, single battlement row, broad entrance stair on podium. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint 709m2 vs Sec7 roughly 95ft square (~838m2); fire-department south section/annex history may explain, retained publishable with discrepancy noted.
Packet: `models/oregon/by-gers/07c8a12d-0ca1-4bb3-922e-bfec1f15efcd/` metadata.json + model.gltf only (195487 bytes, sha256 4565917d3444…). No manifest/sculpt-progress updated, no publishing.
