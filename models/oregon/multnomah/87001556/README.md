---
nrhp_ref: '87001556'
nrhp_refs_all:
- '87001556'
name: Louise Home Hospital and Residence Hall
state: oregon
county: Multnomah
county_slug: multnomah
city: Gresham
address: 722 N.E. One Hundred and Sixty-second Ave.
gers_id: 30db8157-f530-41cc-95a7-594ab04c935d
status: finished
publishable: true
held_reason: null
lon: -122.4956707
lat: 45.5281786
eave_height_m: 8.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001556.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001556.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001556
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
source_script: pipeline/manual/87001556.py
model_file: models/oregon/multnomah/models-by-gers/30db8157-f530-41cc-95a7-594ab04c935d.gltf
index: models/oregon/multnomah/index.yaml
---

# 87001556 — Louise Home Hospital and Residence Hall

722 N.E. One Hundred and Sixty-second Ave., Gresham, Multnomah County, Oregon.

Status **finished**. GERS `30db8157-f530-41cc-95a7-594ab04c935d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001556.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001556 — Louise Home Hospital and Residence Hall, Gresham**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/87001556-Text.pdf` + Photos `conflation/oregon/cache/87001556-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 2.5st brick Georgian Revival 1927 modified V/U wings at 45deg, hipped roof dormers, concrete basement, oriented west; aerial/photo brick hip mass regular sash

Model: bespoke script `pipeline/manual/87001556.py`, rooted in Overture footprint 639 m2, GERS `30db8157-f530-41cc-95a7-594ab04c935d`, front outward azimuth 274 deg, eave 8.2 m, total 11.4 m, 3 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/30db8157-f530-41cc-95a7-594ab04c935d/` (metadata.json + model.gltf only, 300522 bytes, sha256 4d19f0292c893a17…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/87001556-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: string course dividing stories and entrance steps/fanlight missing; added continuous string course, stone steps and arched fanlight panel (Sec7). Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/30db8157-f530-41cc-95a7-594ab04c935d/` metadata.json + model.gltf only (312621 bytes, sha256 475fbc5d42c3…). No manifest/sculpt-progress updated, no publishing.
