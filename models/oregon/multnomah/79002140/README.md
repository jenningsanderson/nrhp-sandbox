---
nrhp_ref: '79002140'
nrhp_refs_all:
- '79002140'
name: Smithson and McKay Brothers Blocks
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 943 and 927 N. Russell St.
gers_id: 52681c20-c8d3-48bb-8a2f-bd541d859090
status: finished
publishable: true
held_reason: null
lon: -122.6767229
lat: 45.541192
eave_height_m: 11.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002140.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002140.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002140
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
source_script: pipeline/manual/79002140.py
model_file: models/oregon/multnomah/models-by-gers/52681c20-c8d3-48bb-8a2f-bd541d859090.gltf
index: models/oregon/multnomah/index.yaml
---

# 79002140 — Smithson and McKay Brothers Blocks

943 and 927 N. Russell St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `52681c20-c8d3-48bb-8a2f-bd541d859090`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002140.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002140 — Smithson and McKay Brothers Blocks, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/79002140-Text.pdf` + Photos `conflation/oregon/cache/79002140-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: two contiguous 3st masonry blocks Smithson 1893 60x100ft + McKay Bros 1890 similar, combined footprint covers both, storefront bays differing entries, arched upper windows cornice; photos brick arched blocks seam/fire escape

Model: bespoke script `pipeline/manual/79002140.py`, rooted in Overture footprint 1048 m2, GERS `52681c20-c8d3-48bb-8a2f-bd541d859090`, front outward azimuth 0 deg, eave 11.4 m, total 12.6 m, 3 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/52681c20-c8d3-48bb-8a2f-bd541d859090/` (metadata.json + model.gltf only, 537296 bytes, sha256 bd6560bf0b7af770…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/79002140-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: duplicated crests (6+8) on two contiguous blocks; removed both rows, added block seam + cornice band distinguishing Smithson/McKay. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/52681c20-c8d3-48bb-8a2f-bd541d859090/` metadata.json + model.gltf only (517671 bytes, sha256 2e02a1d41ea0…). No manifest/sculpt-progress updated, no publishing.
