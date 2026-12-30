---
nrhp_ref: 03000693
nrhp_refs_all:
- 03000693
name: Waggener, JS and Melinda, Farmstead
state: oregon
county: Washington
county_slug: washington
city: Cornelius
address: 34680 SE Firdale Rd.
gers_id: b501c54c-91ee-40fc-9d38-effd56ebe5fb
status: held
publishable: false
held_reason: Ten-feature farmstead ensemble; footprint 90m2 is house fragment only, needs multi-packet/rematch
lon: -123.0415459
lat: 45.4434848
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000693.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000693.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000693
quality:
  verdict: held
  held_reason: Ten-feature farmstead ensemble; footprint 90m2 is house fragment only, needs multi-packet/rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-ensemble-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Ten-feature farmstead ensemble; footprint 90m2 is house
    fragment only, needs multi-packet/rematch | Verdict: held — held confirmed for rematch: Ten-feature
    farmstead ensemble; footprint 90m2 is house fragment only, needs multi-packet/rematch'
sculpt: sculpt.py
source_script: pipeline/manual/03000693.py
model_file: models/oregon/washington/models-by-gers/b501c54c-91ee-40fc-9d38-effd56ebe5fb.gltf
index: models/oregon/washington/index.yaml
---

# 03000693 — Waggener, JS and Melinda, Farmstead

34680 SE Firdale Rd., Cornelius, Washington County, Oregon.

Status **held** — held: Ten-feature farmstead ensemble; footprint 90m2 is house fragment only, needs multi-packet/rematch. GERS `b501c54c-91ee-40fc-9d38-effd56ebe5fb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03000693.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-ensemble-fragment

## Gaps

- Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade
- Render iteration x3 in REVIEW (incl. independent review); fine ornament as bands/blocks, no photo textures

## Judge / review summary

Review verdicts: Verdict: HELD — Ten-feature farmstead ensemble; footprint 90m2 is house fragment only, needs multi-packet/rematch | Verdict: held — held confirmed for rematch: Ten-feature farmstead ensemble; footprint 90m2 is house fragment only, needs multi-packet/rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**03000693 — Waggener, JS and Melinda, Farmstead, Cornelius**

Verdict: HELD — Ten-feature farmstead ensemble; footprint 90m2 is house fragment only, needs multi-packet/rematch

Source: NPS nomination Text `conflation/oregon/cache/03000693-Text.pdf` + Photos `conflation/oregon/cache/03000693-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: farmstead house c1885+1912 1.5st T gable c30x50ft shiplap tin/shingle exposed rafters knee braces, two porches box/tapered columns, 1/1 lower sash; photos farm buildings/barn

Model: bespoke script `pipeline/manual/03000693.py`, rooted in Overture footprint 90 m2, GERS `b501c54c-91ee-40fc-9d38-effd56ebe5fb`, front outward azimuth 186 deg, eave 4.4 m, total 7.6 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-ensemble-fragment.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/b501c54c-91ee-40fc-9d38-effd56ebe5fb/` (metadata.json + model.gltf only, 81125 bytes, sha256 5e6a0ca36ebfeeec…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Ten-feature farmstead ensemble; footprint 90m2 is house fragment only, needs multi-packet/rematch
Source checked: Section 7 re-read (cache `conflation/oregon/cache/03000693-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: T-plan/porches/knee braces not legible on house fragment; added second porch + knee-brace/eave band. Held ten-feature ensemble fragment confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-ensemble-fragment.
Packet: `models/oregon/by-gers/b501c54c-91ee-40fc-9d38-effd56ebe5fb/` metadata.json + model.gltf only (87454 bytes, sha256 9692956af987…). No manifest/sculpt-progress updated, no publishing.
