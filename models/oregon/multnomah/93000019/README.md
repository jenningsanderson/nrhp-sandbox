---
nrhp_ref: '93000019'
nrhp_refs_all:
- '93000019'
name: Wilcox, Theodore B., Country Estate
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3787 SW. 52nd Pl.
gers_id: 8d7f8ce4-5d61-4788-abfc-a4e066b981e8
status: finished
publishable: true
held_reason: null
lon: -122.72933252272728
lat: 45.49632221363636
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000019.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000019.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000019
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
source_script: pipeline/manual/93000019.py
model_file: models/oregon/multnomah/models-by-gers/8d7f8ce4-5d61-4788-abfc-a4e066b981e8.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.72933252272728
  lat: 45.49632221363636
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000160000005a4f0878adae5ec07cd9d1938dbf46405ad93ee4adae5ec05bb9725188bf4640eea9e683afae5ec049d8b79388bf4640f4f3f0afafae5ec06268757286bf46408269bd84afae5ec0bb6bbf6b86bf464088e1d9d4afae5ec09f1c058882bf4640d0ec5ffeafae5ec04619bb8e82bf46400bd7fe29b0ae5ec0b2a7d37080bf4640a703594fadae5ec00c21e7fd7fbf46406c19ba23adae5ec00bd3f71a82bf46407e84ab4dadae5ec0b2cfad2182bf4640780c8ffdacae5ec0cd1e680586bf4640ba8b8bfeabae5ec0e53224dd85bf46408b219452abae5ec0b68075c185bf464085d78926abae5ec09df0b7e287bf46407ea1ecd2abae5ec037e38ffd87bf464001dc2c5eacae5ec0ea17361488bf46400152f6f1abae5ec07678be558dbf46400255922babae5ec0f3c7b4368dbf4640b4441d0cabae5ec0c942cfc18ebf464042df2758adae5ec05254ec1e8fbf46405a4f0878adae5ec07cd9d1938dbf4640
  bbox:
  - -122.7295022
  - 45.4960935
  - -122.7291899
  - 45.4965552
  index_anchor_offset_m: 1.09
---

# 93000019 — Wilcox, Theodore B., Country Estate

3787 SW. 52nd Pl., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8d7f8ce4-5d61-4788-abfc-a4e066b981e8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000019.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000019 — Wilcox, Theodore B., Country Estate, Portland**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text `conflation/oregon/cache/93000019-Text.pdf` + Photos `conflation/oregon/cache/93000019-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Colonial Revival country estate 1915-17 165ft long gray cedar shakes white pilaster corners dentil cornice triglyph frieze, intersecting gables hipped service wing, pedimented dormers blue shutters 8/8+8/12 sash, loggia segmental arches Doric columns porte-cochere broken pediments

Model: bespoke script `pipeline/manual/93000019.py`, rooted in Overture footprint 601 m2, GERS `8d7f8ce4-5d61-4788-abfc-a4e066b981e8`, front outward azimuth 96 deg, eave 7.0 m, total 10.6 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint consistent with nomination dimensions/plan.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/8d7f8ce4-5d61-4788-abfc-a4e066b981e8/` (metadata.json + model.gltf only, 282388 bytes, sha256 ac00093a10100776…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: Section 7 re-read (cache `conflation/oregon/cache/93000019-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: blue shutter strip + columns/pediment obscured loggia segmental arches/porte-cochere; replaced strip with paired blue shutters, added loggia arch panels. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps.
Packet: `models/oregon/by-gers/8d7f8ce4-5d61-4788-abfc-a4e066b981e8/` metadata.json + model.gltf only (291589 bytes, sha256 fe962095d6f6…). No manifest/sculpt-progress updated, no publishing.
