---
nrhp_ref: '100001275'
nrhp_refs_all:
- '100001275'
name: Portland Sanitarium Nurses' Quarters
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6012 SE. Yamhill St.
gers_id: def663b8-687e-4f19-bfad-b3d6863ec530
status: finished
publishable: true
held_reason: null
lon: -122.6015844
lat: 45.5157425
eave_height_m: 11.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001275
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
source_script: pipeline/manual/100001275.py
model_file: models/oregon/multnomah/models-by-gers/def663b8-687e-4f19-bfad-b3d6863ec530.gltf
index: models/oregon/multnomah/index.yaml
---

# 100001275 — Portland Sanitarium Nurses' Quarters

6012 SE. Yamhill St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `def663b8-687e-4f19-bfad-b3d6863ec530`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100001275.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100001275 — Portland Sanitarium Nurses' Quarters, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/100001275-Text.pdf` with embedded photos (separate Photos PDF absent/stub); exterior photo pages viewed. Section 7 read; exterior photos viewed.

Evidence: Sec7+embedded photos: L-plan 1928 Classical Revival brick 3st 133x44ft +1946 International addition, entrance at L crux north, regular sash, flat roof; photos buff/red brick 3st entry stairs canopy

Model: bespoke script `pipeline/manual/100001275.py`, rooted in Overture footprint 921 m2, GERS `def663b8-687e-4f19-bfad-b3d6863ec530`, front outward azimuth 0 deg, eave 11.4 m, total 12.6 m, 3 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/def663b8-687e-4f19-bfad-b3d6863ec530/` (metadata.json + model.gltf only, 359758 bytes, sha256 c5659727dc7df636…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/100001275-Text.pdf`), nomination Text PDF with embedded photos, exterior photo pages viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: pediment canopy floated over L-crux entrance; replaced with flat entrance canopy + steps, distinguished 1946 addition with plainer band. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/def663b8-687e-4f19-bfad-b3d6863ec530/` metadata.json + model.gltf only (365722 bytes, sha256 9adf491b622b…). No manifest/sculpt-progress updated, no publishing.
