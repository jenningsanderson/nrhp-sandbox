---
nrhp_ref: '84003091'
nrhp_refs_all:
- '84003091'
name: Taylor, Peter, House and Haehlen, Gotlieb, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2806 and 2816 SW 1st Ave.
gers_id: fbfd75a7-e805-4795-a0f3-de8c2ab3048b
status: held
publishable: false
held_reason: Footprint 4399m2/88x80m vs two houses (Taylor 26x46ft + Haehlen); merged block/adjacent buildings,
  needs rematch/split
lon: -122.6781501
lat: 45.5124158
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003091.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003091.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003091
quality:
  verdict: held
  held_reason: Footprint 4399m2/88x80m vs two houses (Taylor 26x46ft + Haehlen); merged block/adjacent
    buildings, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-merged-block
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 4399m2/88x80m vs two houses (Taylor 26x46ft
    + Haehlen); merged block/adjacent buildings, needs rematch/split | Verdict: held — held confirmed
    for rematch: Footprint 4399m2/88x80m vs two houses (Taylor 26x46ft + Haehlen); merged block/adjacent
    buildings, needs rematch/split'
sculpt: sculpt.py
source_script: pipeline/manual/84003091.py
model_file: models/oregon/multnomah/models-by-gers/fbfd75a7-e805-4795-a0f3-de8c2ab3048b.gltf
index: models/oregon/multnomah/index.yaml
---

# 84003091 — Taylor, Peter, House and Haehlen, Gotlieb, House

2806 and 2816 SW 1st Ave., Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 4399m2/88x80m vs two houses (Taylor 26x46ft + Haehlen); merged block/adjacent buildings, needs rematch/split. GERS `fbfd75a7-e805-4795-a0f3-de8c2ab3048b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003091.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-block

## Gaps

- Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade
- Render iteration x3 in REVIEW (incl. independent review); fine ornament as bands/blocks, no photo textures

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 4399m2/88x80m vs two houses (Taylor 26x46ft + Haehlen); merged block/adjacent buildings, needs rematch/split | Verdict: held — held confirmed for rematch: Footprint 4399m2/88x80m vs two houses (Taylor 26x46ft + Haehlen); merged block/adjacent buildings, needs rematch/split

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003091 — Taylor, Peter, House and Haehlen, Gotlieb, House, Portland**

Verdict: HELD — Footprint 4399m2/88x80m vs two houses (Taylor 26x46ft + Haehlen); merged block/adjacent buildings, needs rematch/split

Source: NPS nomination Text `conflation/oregon/cache/84003091-Text.pdf` + Photos `conflation/oregon/cache/84003091-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Taylor Italianate 1882 2st drop siding hip wide cornice polygonal bays round windows veranda + Haehlen Queen Anne 1888 1.5st adjacent south; photos two distinct west facades

Model: bespoke script `pipeline/manual/84003091.py`, rooted in Overture footprint 4399 m2, GERS `fbfd75a7-e805-4795-a0f3-de8c2ab3048b`, front outward azimuth 201 deg, eave 7.0 m, total 10.4 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-merged-block.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/fbfd75a7-e805-4795-a0f3-de8c2ab3048b/` (metadata.json + model.gltf only, 798174 bytes, sha256 25f310397ac5a8ce…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Footprint 4399m2/88x80m vs two houses (Taylor 26x46ft + Haehlen); merged block/adjacent buildings, needs rematch/split
Source checked: Section 7 re-read (cache `conflation/oregon/cache/84003091-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: duplicated porch + three dormers on merged two-house block; removed both, added polygonal bay emphasis. Held merged block confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-merged-block.
Packet: `models/oregon/by-gers/fbfd75a7-e805-4795-a0f3-de8c2ab3048b/` metadata.json + model.gltf only (784477 bytes, sha256 321ac7ed1400…). No manifest/sculpt-progress updated, no publishing.
