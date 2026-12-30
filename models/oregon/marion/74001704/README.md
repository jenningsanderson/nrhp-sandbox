---
nrhp_ref: '74001704'
nrhp_refs_all:
- '74001704'
name: Settlemier, Jesse H., House
state: oregon
county: Marion
county_slug: marion
city: Woodburn
address: 355 N. Settlemier Ave.
gers_id: bec7941e-6f72-4fcd-8da8-1e28d35f4717
status: held
publishable: false
held_reason: Footprint 119m2 too small for 2st+attic 11-room house with wings/tower/porte-cochere; fragment,
  needs rematch
lon: -122.8609608
lat: 45.147251
eave_height_m: 6.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001704.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001704.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001704
quality:
  verdict: held
  held_reason: Footprint 119m2 too small for 2st+attic 11-room house with wings/tower/porte-cochere; fragment,
    needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 119m2 too small for 2st+attic 11-room house
    with wings/tower/porte-cochere; fragment, needs rematch | Verdict: held — held confirmed for rematch:
    Footprint 119m2 too small for 2st+attic 11-room house with wings/tower/porte-cochere; fragment, needs
    rematch'
sculpt: sculpt.py
source_script: pipeline/manual/74001704.py
model_file: models/oregon/marion/models-by-gers/bec7941e-6f72-4fcd-8da8-1e28d35f4717.gltf
index: models/oregon/marion/index.yaml
---

# 74001704 — Settlemier, Jesse H., House

355 N. Settlemier Ave., Woodburn, Marion County, Oregon.

Status **held** — held: Footprint 119m2 too small for 2st+attic 11-room house with wings/tower/porte-cochere; fragment, needs rematch. GERS `bec7941e-6f72-4fcd-8da8-1e28d35f4717`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001704.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment

## Gaps

- Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade
- Render iteration x3 in REVIEW (incl. independent review); fine ornament as bands/blocks, no photo textures

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 119m2 too small for 2st+attic 11-room house with wings/tower/porte-cochere; fragment, needs rematch | Verdict: held — held confirmed for rematch: Footprint 119m2 too small for 2st+attic 11-room house with wings/tower/porte-cochere; fragment, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001704 — Settlemier, Jesse H., House, Woodburn**

Verdict: HELD — Footprint 119m2 too small for 2st+attic 11-room house with wings/tower/porte-cochere; fragment, needs rematch

Source: NPS nomination Text `conflation/oregon/cache/74001704-Text.pdf` + Photos `conflation/oregon/cache/74001704-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: Late Queen Anne 1889 2st+attic central hip gabled N/E wings, NE rounded tower conical candle-snuffer roof two-story concentric porch balcony, porte-cochere, shingled skirt frieze; photos tower porch

Model: bespoke script `pipeline/manual/74001704.py`, rooted in Overture footprint 119 m2, GERS `bec7941e-6f72-4fcd-8da8-1e28d35f4717`, front outward azimuth 108 deg, eave 6.8 m, total 11.2 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-fragment.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/bec7941e-6f72-4fcd-8da8-1e28d35f4717/` (metadata.json + model.gltf only, 102718 bytes, sha256 2f7222db95ac2b38…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Footprint 119m2 too small for 2st+attic 11-room house with wings/tower/porte-cochere; fragment, needs rematch
Source checked: Section 7 re-read (cache `conflation/oregon/cache/74001704-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: two porch roofs read as floating duplicates; kept evidenced two-story concentric porch but added balcony rail/posts linking levels + porte-cochere slab. Held fragment confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-fragment.
Packet: `models/oregon/by-gers/bec7941e-6f72-4fcd-8da8-1e28d35f4717/` metadata.json + model.gltf only (110785 bytes, sha256 0442a8727dc8…). No manifest/sculpt-progress updated, no publishing.
