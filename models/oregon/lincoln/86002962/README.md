---
nrhp_ref: '86002962'
nrhp_refs_all:
- '86002962'
name: New Cliff House
state: oregon
county: Lincoln
county_slug: lincoln
city: Newport
address: 267 N.W. CLiff St.
gers_id: 9de34990-b435-4e04-942a-85fa89d46e01
status: held
publishable: false
held_reason: Footprint 360m2 vs c.80x30ft +10x27ft projection (c.250m2); merges auxiliary/addition mass,
  needs rematch
lon: -124.0621358
lat: 44.6382561
eave_height_m: 9.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002962.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002962.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002962
quality:
  verdict: held
  held_reason: Footprint 360m2 vs c.80x30ft +10x27ft projection (c.250m2); merges auxiliary/addition mass,
    needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 360m2 vs c.80x30ft +10x27ft projection (c.250m2);
    merges auxiliary/addition mass, needs rematch | Verdict: held — held confirmed for rematch: Footprint
    360m2 vs c.80x30ft +10x27ft projection (c.250m2); merges auxiliary/addition mass, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/86002962.py
model_file: models/oregon/lincoln/models-by-gers/9de34990-b435-4e04-942a-85fa89d46e01.gltf
index: models/oregon/lincoln/index.yaml
---

# 86002962 — New Cliff House

267 N.W. CLiff St., Newport, Lincoln County, Oregon.

Status **held** — held: Footprint 360m2 vs c.80x30ft +10x27ft projection (c.250m2); merges auxiliary/addition mass, needs rematch. GERS `9de34990-b435-4e04-942a-85fa89d46e01`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002962.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade
- Render iteration x3 in REVIEW (incl. independent review); fine ornament as bands/blocks, no photo textures

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 360m2 vs c.80x30ft +10x27ft projection (c.250m2); merges auxiliary/addition mass, needs rematch | Verdict: held — held confirmed for rematch: Footprint 360m2 vs c.80x30ft +10x27ft projection (c.250m2); merges auxiliary/addition mass, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002962 — New Cliff House, Newport**

Verdict: HELD — Footprint 360m2 vs c.80x30ft +10x27ft projection (c.250m2); merges auxiliary/addition mass, needs rematch

Source: NPS nomination Text `conflation/oregon/cache/86002962-Text.pdf` + Photos `conflation/oregon/cache/86002962-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: L-shaped cross-gabled Craftsman hotel 1913, 3st east 4st ocean west, shingle walls, intersecting gables one higher, balconies/fire escapes; photos tall shingled gable east, long north side

Model: bespoke script `pipeline/manual/86002962.py`, rooted in Overture footprint 360 m2, GERS `9de34990-b435-4e04-942a-85fa89d46e01`, front outward azimuth 89 deg, eave 9.6 m, total 13.2 m, 3 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-oversize-merged.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/9de34990-b435-4e04-942a-85fa89d46e01/` (metadata.json + model.gltf only, 224168 bytes, sha256 215300530e57a1cf…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Footprint 360m2 vs c.80x30ft +10x27ft projection (c.250m2); merges auxiliary/addition mass, needs rematch
Source checked: Section 7 re-read (cache `conflation/oregon/cache/86002962-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: parapet crests not on steep shingle hotel; removed, added east cross-gable panel + balcony rails emphasis. Held confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-oversize-merged.
Packet: `models/oregon/by-gers/9de34990-b435-4e04-942a-85fa89d46e01/` metadata.json + model.gltf only (230647 bytes, sha256 56c109f58bc6…). No manifest/sculpt-progress updated, no publishing.
