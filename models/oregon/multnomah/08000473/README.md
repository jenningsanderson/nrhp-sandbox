---
nrhp_ref: 08000473
nrhp_refs_all:
- 08000473
name: Mount Hood Masonic Temple
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5308 N. Commercial Ave.
gers_id: 5e2c6560-6e2f-4a89-8e31-a05376d6cb66
status: held
publishable: false
held_reason: Footprint 2002m2/67x50m vs rectangular temple on south end of 100x200ft parcel (north parking);
  merges parking/adjacent mass, needs rematch
lon: -122.672386
lat: 45.5637542
eave_height_m: 11.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000473.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000473.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000473
quality:
  verdict: held
  held_reason: Footprint 2002m2/67x50m vs rectangular temple on south end of 100x200ft parcel (north parking);
    merges parking/adjacent mass, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-merged-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 2002m2/67x50m vs rectangular temple on south
    end of 100x200ft parcel (north parking); merges parking/adjacent mass, needs rematch | Verdict: held
    — held confirmed for rematch: Footprint 2002m2/67x50m vs rectangular temple on south end of 100x200ft
    parcel (north parking); merges parking/adjacent mass, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/08000473.py
model_file: models/oregon/multnomah/models-by-gers/5e2c6560-6e2f-4a89-8e31-a05376d6cb66.gltf
index: models/oregon/multnomah/index.yaml
---

# 08000473 — Mount Hood Masonic Temple

5308 N. Commercial Ave., Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 2002m2/67x50m vs rectangular temple on south end of 100x200ft parcel (north parking); merges parking/adjacent mass, needs rematch. GERS `5e2c6560-6e2f-4a89-8e31-a05376d6cb66`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08000473.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-oversize

## Gaps

- Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade
- Render iteration x3 in REVIEW (incl. independent review); fine ornament as bands/blocks, no photo textures

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 2002m2/67x50m vs rectangular temple on south end of 100x200ft parcel (north parking); merges parking/adjacent mass, needs rematch | Verdict: held — held confirmed for rematch: Footprint 2002m2/67x50m vs rectangular temple on south end of 100x200ft parcel (north parking); merges parking/adjacent mass, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08000473 — Mount Hood Masonic Temple, Portland**

Verdict: HELD — Footprint 2002m2/67x50m vs rectangular temple on south end of 100x200ft parcel (north parking); merges parking/adjacent mass, needs rematch

Source: NPS nomination Text `conflation/oregon/cache/08000473-Text.pdf` + Photos `conflation/oregon/cache/08000473-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 3st Georgian Revival red brick cast-stone trim, west Commercial Ave engaged portico pediment four Doric pilasters Masonic medallion acroteria, recessed outer bays 1/1 sash belt course; photos brick portico long side

Model: bespoke script `pipeline/manual/08000473.py`, rooted in Overture footprint 2002 m2, GERS `5e2c6560-6e2f-4a89-8e31-a05376d6cb66`, front outward azimuth 270 deg, eave 11.0 m, total 13.2 m, 3 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-merged-oversize.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/5e2c6560-6e2f-4a89-8e31-a05376d6cb66/` (metadata.json + model.gltf only, 544523 bytes, sha256 1199731007215e10…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Footprint 2002m2/67x50m vs rectangular temple on south end of 100x200ft parcel (north parking); merges parking/adjacent mass, needs rematch
Source checked: Section 7 re-read (cache `conflation/oregon/cache/08000473-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: portico duplicated at two scales (columns+pediment twice); removed smaller first set, kept engaged west portico, added Masonic medallion panel. Held merged parking/adjacent footprint confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-merged-oversize.
Packet: `models/oregon/by-gers/5e2c6560-6e2f-4a89-8e31-a05376d6cb66/` metadata.json + model.gltf only (531562 bytes, sha256 7e4e01ed3e6c…). No manifest/sculpt-progress updated, no publishing.
