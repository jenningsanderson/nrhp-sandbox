---
nrhp_ref: '80004547'
nrhp_refs_all:
- '80004547'
name: Smith, Milton W., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 0305 SW Curry Ave.
gers_id: 8ff32e40-213f-43ce-bb1f-846955a7993b
status: held
publishable: false
held_reason: Footprint 129m2/16.1x7.9m narrow slice of large 2.5st house with verandah/bay; fragment,
  needs rematch
lon: -122.6756212
lat: 45.4980731
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004547.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004547.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004547
quality:
  verdict: held
  held_reason: Footprint 129m2/16.1x7.9m narrow slice of large 2.5st house with verandah/bay; fragment,
    needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 129m2/16.1x7.9m narrow slice of large 2.5st
    house with verandah/bay; fragment, needs rematch | Verdict: held — held confirmed for rematch: Footprint
    129m2/16.1x7.9m narrow slice of large 2.5st house with verandah/bay; fragment, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/80004547.py
model_file: models/oregon/multnomah/models-by-gers/8ff32e40-213f-43ce-bb1f-846955a7993b.gltf
index: models/oregon/multnomah/index.yaml
---

# 80004547 — Smith, Milton W., House

0305 SW Curry Ave., Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 129m2/16.1x7.9m narrow slice of large 2.5st house with verandah/bay; fragment, needs rematch. GERS `8ff32e40-213f-43ce-bb1f-846955a7993b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80004547.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment

## Gaps

- Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade
- Render iteration x3 in REVIEW (incl. independent review); fine ornament as bands/blocks, no photo textures

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 129m2/16.1x7.9m narrow slice of large 2.5st house with verandah/bay; fragment, needs rematch | Verdict: held — held confirmed for rematch: Footprint 129m2/16.1x7.9m narrow slice of large 2.5st house with verandah/bay; fragment, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80004547 — Smith, Milton W., House, Portland**

Verdict: HELD — Footprint 129m2/16.1x7.9m narrow slice of large 2.5st house with verandah/bay; fragment, needs rematch

Source: NPS nomination Text `conflation/oregon/cache/80004547-Text.pdf` + Photos `conflation/oregon/cache/80004547-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Colonial Revival 1891-92 2.5st weatherboard hip roof wood shakes prominent dormers E/S/W, east 2st bay, long south verandah balcony round columns dentils, four chimneys; photos hip dormer verandah bay

Model: bespoke script `pipeline/manual/80004547.py`, rooted in Overture footprint 129 m2, GERS `8ff32e40-213f-43ce-bb1f-846955a7993b`, front outward azimuth 180 deg, eave 7.2 m, total 10.6 m, 3 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-fragment.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/8ff32e40-213f-43ce-bb1f-846955a7993b/` (metadata.json + model.gltf only, 138709 bytes, sha256 d8e6ab65ef4b2d98…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Footprint 129m2/16.1x7.9m narrow slice of large 2.5st house with verandah/bay; fragment, needs rematch
Source checked: Section 7 re-read (cache `conflation/oregon/cache/80004547-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: east two-story bay missing, verandah balcony not legible; added bay + balcony rail. Held narrow-slice fragment confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-fragment.
Packet: `models/oregon/by-gers/8ff32e40-213f-43ce-bb1f-846955a7993b/` metadata.json + model.gltf only (143911 bytes, sha256 d312b1efbef3…). No manifest/sculpt-progress updated, no publishing.
