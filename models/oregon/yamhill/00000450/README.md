---
nrhp_ref: '00000450'
nrhp_refs_all:
- '00000450'
name: Union Block
state: oregon
county: Yamhill
county_slug: yamhill
city: Newberg
address: 610-620 W. First St.
gers_id: ef22fd4e-ea97-4fce-889e-53d0127a2bc8
status: held
publishable: false
held_reason: Footprint 1549m2 vs 115x85ft block +20x70ft warehouse (c1038m2); merges adjacent mass, needs
  rematch
lon: -122.973261
lat: 45.3000509
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000450.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000450.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000450
quality:
  verdict: held
  held_reason: Footprint 1549m2 vs 115x85ft block +20x70ft warehouse (c1038m2); merges adjacent mass,
    needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 1549m2 vs 115x85ft block +20x70ft warehouse
    (c1038m2); merges adjacent mass, needs rematch | Verdict: held — held confirmed for rematch: Footprint
    1549m2 vs 115x85ft block +20x70ft warehouse (c1038m2); merges adjacent mass, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/00000450.py
model_file: models/oregon/yamhill/models-by-gers/ef22fd4e-ea97-4fce-889e-53d0127a2bc8.gltf
index: models/oregon/yamhill/index.yaml
---

# 00000450 — Union Block

610-620 W. First St., Newberg, Yamhill County, Oregon.

Status **held** — held: Footprint 1549m2 vs 115x85ft block +20x70ft warehouse (c1038m2); merges adjacent mass, needs rematch. GERS `ef22fd4e-ea97-4fce-889e-53d0127a2bc8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000450.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade
- Render iteration x3 in REVIEW (incl. independent review); fine ornament as bands/blocks, no photo textures

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 1549m2 vs 115x85ft block +20x70ft warehouse (c1038m2); merges adjacent mass, needs rematch | Verdict: held — held confirmed for rematch: Footprint 1549m2 vs 115x85ft block +20x70ft warehouse (c1038m2); merges adjacent mass, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00000450 — Union Block, Newberg**

Verdict: HELD — Footprint 1549m2 vs 115x85ft block +20x70ft warehouse (c1038m2); merges adjacent mass, needs rematch

Source: NPS nomination Text `conflation/oregon/cache/00000450-Text.pdf` + Photos `conflation/oregon/cache/00000450-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 2st Classical Revival masonry 1907 115x85ft light-buff brick dark quoins belt keystone lintels, flat roof low parapet wide sea-foam cornice modillions, north three commercial bays balcony French doors; photos buff corner block

Model: bespoke script `pipeline/manual/00000450.py`, rooted in Overture footprint 1549 m2, GERS `ef22fd4e-ea97-4fce-889e-53d0127a2bc8`, front outward azimuth 0 deg, eave 8.2 m, total 9.4 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-oversize-merged.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/ef22fd4e-ea97-4fce-889e-53d0127a2bc8/` (metadata.json + model.gltf only, 229755 bytes, sha256 4d4d58670740436a…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Footprint 1549m2 vs 115x85ft block +20x70ft warehouse (c1038m2); merges adjacent mass, needs rematch
Source checked: Section 7 re-read (cache `conflation/oregon/cache/00000450-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: crests + full-height columns/entablature not on Classical Revival block; removed both, sea-foam cornice + north balcony kept/emphasised. Held merged adjacent mass confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-oversize-merged.
Packet: `models/oregon/by-gers/ef22fd4e-ea97-4fce-889e-53d0127a2bc8/` metadata.json + model.gltf only (198081 bytes, sha256 ba94d2ba49e3…). No manifest/sculpt-progress updated, no publishing.
