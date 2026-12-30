---
nrhp_ref: '78002292'
nrhp_refs_all:
- '78002292'
name: Liberty Building
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 201 W. Main St.
gers_id: 119b24b0-a019-454b-b7f3-22d65db0eba3
status: held
publishable: false
held_reason: Footprint 217m2 vs nomination 47x140ft (611m2) four-story block; fragment only, needs rematch
lon: -122.8873341
lat: 42.3248738
eave_height_m: 14.5
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002292.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002292.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002292
quality:
  verdict: held
  held_reason: Footprint 217m2 vs nomination 47x140ft (611m2) four-story block; fragment only, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 217m2 vs nomination 47x140ft (611m2) four-story
    block; fragment only, needs rematch | Verdict: held — held confirmed for rematch: Footprint 217m2
    vs nomination 47x140ft (611m2) four-story block; fragment only, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/78002292.py
model_file: models/oregon/jackson/models-by-gers/119b24b0-a019-454b-b7f3-22d65db0eba3.gltf
index: models/oregon/jackson/index.yaml
---

# 78002292 — Liberty Building

201 W. Main St., Medford, Jackson County, Oregon.

Status **held** — held: Footprint 217m2 vs nomination 47x140ft (611m2) four-story block; fragment only, needs rematch. GERS `119b24b0-a019-454b-b7f3-22d65db0eba3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002292.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment

## Gaps

- Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade
- Render iteration x3 in REVIEW (incl. independent review); fine ornament as bands/blocks, no photo textures

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 217m2 vs nomination 47x140ft (611m2) four-story block; fragment only, needs rematch | Verdict: held — held confirmed for rematch: Footprint 217m2 vs nomination 47x140ft (611m2) four-story block; fragment only, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002292 — Liberty Building, Medford**

Verdict: HELD — Footprint 217m2 vs nomination 47x140ft (611m2) four-story block; fragment only, needs rematch

Source: NPS nomination Text `conflation/oregon/cache/78002292-Text.pdf` + Photos `conflation/oregon/cache/78002292-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 4st red-brick office, granite belt courses, flat-arched street windows, bracketed pressed-metal cornice projecting 3ft, granite coping, NE flagpole; photo dark brick corner block

Model: bespoke script `pipeline/manual/78002292.py`, rooted in Overture footprint 217 m2, GERS `119b24b0-a019-454b-b7f3-22d65db0eba3`, front outward azimuth 0 deg, eave 14.5 m, total 15.4 m, 4 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-fragment.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/119b24b0-a019-454b-b7f3-22d65db0eba3/` (metadata.json + model.gltf only, 309870 bytes, sha256 ca43d89898b843e4…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Footprint 217m2 vs nomination 47x140ft (611m2) four-story block; fragment only, needs rematch
Source checked: Section 7 re-read (cache `conflation/oregon/cache/78002292-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: duplicated floating parapet crests (count1+count6) not in photo; removed both, added cornice band + NE flagpole. Held fragment confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-fragment.
Packet: `models/oregon/by-gers/119b24b0-a019-454b-b7f3-22d65db0eba3/` metadata.json + model.gltf only (303204 bytes, sha256 b41f3ce230fb…). No manifest/sculpt-progress updated, no publishing.
