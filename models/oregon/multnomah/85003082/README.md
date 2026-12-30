---
nrhp_ref: '85003082'
nrhp_refs_all:
- '85003082'
name: Powers, Ira F., Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 804--810 S.W. Third Ave.
gers_id: 6f19622d-5617-4040-a566-d1daa2564a0c
status: held
publishable: false
held_reason: Footprint 357m2 vs 100x100ft parcel building (929m2); fragment only, needs rematch
lon: -122.6753956
lat: 45.5170825
eave_height_m: 22.5
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003082
quality:
  verdict: held
  held_reason: Footprint 357m2 vs 100x100ft parcel building (929m2); fragment only, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 357m2 vs 100x100ft parcel building (929m2);
    fragment only, needs rematch | Verdict: held — held confirmed for rematch: Footprint 357m2 vs 100x100ft
    parcel building (929m2); fragment only, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/85003082.py
model_file: models/oregon/multnomah/models-by-gers/6f19622d-5617-4040-a566-d1daa2564a0c.gltf
index: models/oregon/multnomah/index.yaml
---

# 85003082 — Powers, Ira F., Building

804--810 S.W. Third Ave., Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 357m2 vs 100x100ft parcel building (929m2); fragment only, needs rematch. GERS `6f19622d-5617-4040-a566-d1daa2564a0c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003082.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment

## Gaps

- Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade
- Render iteration x3 in REVIEW (incl. independent review); fine ornament as bands/blocks, no photo textures

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 357m2 vs 100x100ft parcel building (929m2); fragment only, needs rematch | Verdict: held — held confirmed for rematch: Footprint 357m2 vs 100x100ft parcel building (929m2); fragment only, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003082 — Powers, Ira F., Building, Portland**

Verdict: HELD — Footprint 357m2 vs 100x100ft parcel building (929m2); fragment only, needs rematch

Source: NPS nomination Text `conflation/oregon/cache/85003082-Text.pdf` + Photos `conflation/oregon/cache/85003082-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: 6st Commercial Style buff pressed-brick piers on brick base, five bays N/W tripartite windows, plate-glass storefronts 45deg NW corner entrance; photo Director's Building buff grid awning

Model: bespoke script `pipeline/manual/85003082.py`, rooted in Overture footprint 357 m2, GERS `6f19622d-5617-4040-a566-d1daa2564a0c`, front outward azimuth 291 deg, eave 22.5 m, total 24.0 m, 6 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-fragment.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/6f19622d-5617-4040-a566-d1daa2564a0c/` (metadata.json + model.gltf only, 303927 bytes, sha256 61e748c516a833f2…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Footprint 357m2 vs 100x100ft parcel building (929m2); fragment only, needs rematch
Source checked: Section 7 re-read (cache `conflation/oregon/cache/85003082-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: parapet crests + duplicated storefront panels not evidenced; removed both, added 45-degree corner entrance panel emphasis. Held fragment confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-fragment.
Packet: `models/oregon/by-gers/6f19622d-5617-4040-a566-d1daa2564a0c/` metadata.json + model.gltf only (290103 bytes, sha256 d8891791dc5f…). No manifest/sculpt-progress updated, no publishing.
