---
nrhp_ref: '93000019'
nrhp_refs_all:
- '93000019'
name: Wilcox, Theodore B., Country Estate
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3787 SW. 52nd Pl.
gers_id: 8d7f8ce4-5d61-4788-abfc-a4e066b981e8
status: finished
publishable: true
held_reason: null
lon: -122.7293346
lat: 45.4963125
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000019.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000019.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000019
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
source_script: pipeline/manual/93000019.py
model_file: models/oregon/multnomah/models-by-gers/8d7f8ce4-5d61-4788-abfc-a4e066b981e8.gltf
index: models/oregon/multnomah/index.yaml
---

# 93000019 — Wilcox, Theodore B., Country Estate

3787 SW. 52nd Pl., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8d7f8ce4-5d61-4788-abfc-a4e066b981e8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000019.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000019 — Wilcox, Theodore B., Country Estate, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/93000019-Text.pdf` + Photos `conflation/oregon/cache/93000019-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Colonial Revival country estate 1915-17 165ft long gray cedar shakes white pilaster corners dentil cornice triglyph frieze, intersecting gables hipped service wing, pedimented dormers blue shutters 8/8+8/12 sash, loggia segmental arches Doric columns porte-cochere broken pediments

Model: bespoke script `pipeline/manual/93000019.py`, rooted in Overture footprint 601 m2, GERS `8d7f8ce4-5d61-4788-abfc-a4e066b981e8`, front outward azimuth 96 deg, eave 7.0 m, total 10.6 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/8d7f8ce4-5d61-4788-abfc-a4e066b981e8/` (metadata.json + model.gltf only, 282388 bytes, sha256 ac00093a10100776…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/93000019-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: blue shutter strip + columns/pediment obscured loggia segmental arches/porte-cochere; replaced strip with paired blue shutters, added loggia arch panels. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/8d7f8ce4-5d61-4788-abfc-a4e066b981e8/` metadata.json + model.gltf only (291589 bytes, sha256 fe962095d6f6…). No manifest/sculpt-progress updated, no publishing.
