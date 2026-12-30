---
nrhp_ref: '91000141'
nrhp_refs_all:
- '91000141'
name: Zimmerman, Walter S., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1840 SW. Hawthorne Terr.
gers_id: 42071a63-17cc-47eb-8cdd-f8aed9f51bdc
status: finished
publishable: true
held_reason: null
lon: -122.6991113
lat: 45.5076523
eave_height_m: 6.8
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000141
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
source_script: pipeline/manual/91000141.py
model_file: models/oregon/multnomah/models-by-gers/42071a63-17cc-47eb-8cdd-f8aed9f51bdc.gltf
index: models/oregon/multnomah/index.yaml
---

# 91000141 — Zimmerman, Walter S., House

1840 SW. Hawthorne Terr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `42071a63-17cc-47eb-8cdd-f8aed9f51bdc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000141.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000141 — Zimmerman, Walter S., House, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/91000141-Text.pdf` + Photos `conflation/oregon/cache/91000141-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Wade Pipes house 1931 L wings c80ft, brick first Flemish bond salmon-brown, steep combination shingle roofs, round stair tower at L angle curved sash, steel casements bow windows east, arched brick entry arcaded porch polygonal breakfast room; photos steep gables brick/stucco

Model: bespoke script `pipeline/manual/91000141.py`, rooted in Overture footprint 395 m2, GERS `42071a63-17cc-47eb-8cdd-f8aed9f51bdc`, front outward azimuth 290 deg, eave 6.8 m, total 10.8 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/42071a63-17cc-47eb-8cdd-f8aed9f51bdc/` (metadata.json + model.gltf only, 319771 bytes, sha256 9f83f8500daa7bee…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/91000141-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: tower at front corner vs round stair tower at L angle, arcaded porch/bow windows weak; kept tower (footprint-rooted, labelled), added two-arched arcaded porch panels + bow window. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/42071a63-17cc-47eb-8cdd-f8aed9f51bdc/` metadata.json + model.gltf only (331868 bytes, sha256 3be84e06e50f…). No manifest/sculpt-progress updated, no publishing.
