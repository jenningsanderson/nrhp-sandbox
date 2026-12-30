---
nrhp_ref: 01000935
nrhp_refs_all:
- 01000935
name: McGraw, Donald and Ruth, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 01845 SW Military Rd.
gers_id: 48e8c067-e88b-4fb7-ad56-f7d945b54ac3
status: finished
publishable: true
held_reason: null
lon: -122.6597661
lat: 45.4395045
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000935.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000935.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000935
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
source_script: pipeline/manual/01000935.py
model_file: models/oregon/multnomah/models-by-gers/48e8c067-e88b-4fb7-ad56-f7d945b54ac3.gltf
index: models/oregon/multnomah/index.yaml
---

# 01000935 — McGraw, Donald and Ruth, House

01845 SW Military Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `48e8c067-e88b-4fb7-ad56-f7d945b54ac3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000935.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**01000935 — McGraw, Donald and Ruth, House, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/01000935-Text.pdf` + Photos `conflation/oregon/cache/01000935-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Colonial Revival 1932 L-plan 2st main +1.5st garage wing, lapped siding shutters, recessed pedimented portal Corinthian pilasters, large white brick chimney west, circular drive; photos long white shuttered facade

Model: bespoke script `pipeline/manual/01000935.py`, rooted in Overture footprint 366 m2, GERS `48e8c067-e88b-4fb7-ad56-f7d945b54ac3`, front outward azimuth 285 deg, eave 6.8 m, total 9.8 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/48e8c067-e88b-4fb7-ad56-f7d945b54ac3/` (metadata.json + model.gltf only, 189219 bytes, sha256 c6cffb7d38f03beb…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/01000935-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: shutter panels were a continuous accent strip across portal; replaced with paired dark shutters flanking front windows, white chimney emphasis. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/48e8c067-e88b-4fb7-ad56-f7d945b54ac3/` metadata.json + model.gltf only (184611 bytes, sha256 35f9e8b060c3…). No manifest/sculpt-progress updated, no publishing.
