---
nrhp_ref: '86002851'
nrhp_refs_all:
- '86002851'
name: Old First National Bank Building
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 388 State St. NE
gers_id: b8721796-4b83-44df-bd4b-944b97f140f8
status: finished
publishable: true
held_reason: null
lon: -123.0392438625
lat: 44.9397531875
eave_height_m: 41.0
total_height_m: 44.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002851.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002851.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002851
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
source_script: pipeline/manual/86002851.py
model_file: models/oregon/marion/models-by-gers/b8721796-4b83-44df-bd4b-944b97f140f8.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.0392438625
  lat: 44.9397531875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000008000000b2d5e59480c25ec0e47b90af4e7846408ddc894883c25ec0964eda0a507846408689ab6f85c25ec0db190170477846403993db9b84c25ec0050f780547784640f25cdf8783c25ec0ac53e57b46784640815f7e0283c25ec095b5f237467846400ba249bd82c25ec0be068e1546784640b2d5e59480c25ec0e47b90af4e784640
  bbox:
  - -123.0393943
  - 44.9396388
  - -123.039098
  - 44.9399427
  index_anchor_offset_m: 4.15
---

# 86002851 — Old First National Bank Building

388 State St. NE, Salem, Marion County, Oregon.

Status **finished**. GERS `b8721796-4b83-44df-bd4b-944b97f140f8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002851.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002851 — Old First National Bank Building, Salem**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/86002851-Text.pdf` + Photos `conflation/oregon/cache/86002851-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 11st Romanesque reinforced-concrete 45x100ft c145ft, gray stucco pink sandstone base, 2st base arched entrance/arcade, belt dentils, 7st shaft paired casements, 2st terminal; photos narrow north tower east grid

Model: bespoke script `pipeline/manual/86002851.py`, rooted in Overture footprint 427 m2, GERS `b8721796-4b83-44df-bd4b-944b97f140f8`, front outward azimuth 19 deg, eave 41.0 m, total 44.2 m, 11 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/b8721796-4b83-44df-bd4b-944b97f140f8/` (metadata.json + model.gltf only, 1047904 bytes, sha256 7b9a8df43817cb1b…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/86002851-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: every shaft window arched; Sec7 arches only pink-sandstone base + terminal. Kept base arch panels, added terminal belt + paired-casement mullions to de-emphasise shaft arches (arch caps remain labelled gap). Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/b8721796-4b83-44df-bd4b-944b97f140f8/` metadata.json + model.gltf only (1051945 bytes, sha256 68872460cc04…). No manifest/sculpt-progress updated, no publishing.
