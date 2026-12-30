---
nrhp_ref: '89000054'
nrhp_refs_all:
- '89000054'
name: Sherman, Eleanor, House
state: oregon
county: Polk
county_slug: polk
city: Monmouth
address: 175 N. Craven St.
gers_id: b19f6742-a4b4-4a14-b141-1025493b52a2
status: finished
publishable: true
held_reason: null
lon: -123.2264846
lat: 44.8493298
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000054.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000054.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000054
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
source_script: pipeline/manual/89000054.py
model_file: models/oregon/polk/models-by-gers/b19f6742-a4b4-4a14-b141-1025493b52a2.gltf
index: models/oregon/polk/index.yaml
---

# 89000054 — Sherman, Eleanor, House

175 N. Craven St., Monmouth, Polk County, Oregon.

Status **finished**. GERS `b19f6742-a4b4-4a14-b141-1025493b52a2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000054.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000054 — Sherman, Eleanor, House, Monmouth**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/89000054-Text.pdf` + Photos `conflation/oregon/cache/89000054-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Queen Anne/Eastlake 2st hip core gabled pavilions W/N/E beveled ground, kitchen ell south, north wrap veranda diagonal gables spindle frieze, drop siding tall 1/1 sash, brick chimney; historic west photo

Model: bespoke script `pipeline/manual/89000054.py`, rooted in Overture footprint 174 m2, GERS `b19f6742-a4b4-4a14-b141-1025493b52a2`, front outward azimuth 272 deg, eave 6.4 m, total 9.8 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/b19f6742-a4b4-4a14-b141-1025493b52a2/` (metadata.json + model.gltf only, 120720 bytes, sha256 333a0fda49f05887…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/89000054-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: single dormer + porch pediment obscured gabled pavilions/diagonal veranda gables; removed dormer, added pavilion gable panels. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/b19f6742-a4b4-4a14-b141-1025493b52a2/` metadata.json + model.gltf only (117404 bytes, sha256 1a2b55c8088f…). No manifest/sculpt-progress updated, no publishing.
