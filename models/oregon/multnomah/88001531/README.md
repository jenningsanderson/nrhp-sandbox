---
nrhp_ref: '88001531'
nrhp_refs_all:
- '88001531'
name: Lipman--Wolfe and Company Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 521 SW Fifth Ave.
gers_id: b0d6b5e3-00e7-4192-8901-30f48a172249
status: finished
publishable: true
held_reason: null
lon: -122.6773836625
lat: 45.5199118
eave_height_m: 38.0
total_height_m: 41.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001531.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001531.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001531
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint 2036m2 somewhat larger than 100x200ft lot (1858m2); block mass retained,
    uniform height approximation
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/88001531.py
model_file: models/oregon/multnomah/models-by-gers/b0d6b5e3-00e7-4192-8901-30f48a172249.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6773836625
  lat: 45.5199118
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000080000007fedaa5159ab5ec01d2a7c6c81c246408d09319754ab5ec0eaf29ce392c246400f6c4bd356ab5ec061db471394c2464025e428e55aab5ec0ad86c43d96c2464036bfab2f5cab5ec02de8627891c2464071d4c0455dab5ec08ee89e758dc2464017c8a29f5fab5ec0e0bda3c684c246407fedaa5159ab5ec01d2a7c6c81c24640
  bbox:
  - -122.6777114
  - 45.5195747
  - -122.677038
  - 45.52021
  index_anchor_offset_m: 11.65
---

# 88001531 — Lipman--Wolfe and Company Building

521 SW Fifth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b0d6b5e3-00e7-4192-8901-30f48a172249`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001531.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 2036m2 somewhat larger than 100x200ft lot (1858m2); block mass retained, uniform height approximation

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001531 — Lipman--Wolfe and Company Building, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/88001531-Text.pdf` + Photos `conflation/oregon/cache/88001531-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 10st+mezzanine Commercial Style steel frame white glazed terra-cotta, 100x200ft lot fronts Washington/Alder/Fifth, regular bay grid storefront base cornice; photo NE corner white grid tower

Model: bespoke script `pipeline/manual/88001531.py`, rooted in Overture footprint 2036 m2, GERS `b0d6b5e3-00e7-4192-8901-30f48a172249`, front outward azimuth 291 deg, eave 38.0 m, total 41.9 m, 10 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint 2036m2 somewhat larger than 100x200ft lot (1858m2); block mass retained, uniform height approximation.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/b0d6b5e3-00e7-4192-8901-30f48a172249/` (metadata.json + model.gltf only, 1065170 bytes, sha256 58cc258a1594df0a…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/88001531-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: floating parapet crests not evidenced on terra-cotta grid block; removed, added mechanical penthouse/elevator mass on bare flat roof (Sec7). Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint 2036m2 somewhat larger than 100x200ft lot (1858m2); block mass retained, uniform height approximation.
Packet: `models/oregon/by-gers/b0d6b5e3-00e7-4192-8901-30f48a172249/` metadata.json + model.gltf only (1054808 bytes, sha256 5923b6c91d41…). No manifest/sculpt-progress updated, no publishing.
