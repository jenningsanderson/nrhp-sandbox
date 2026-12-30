---
nrhp_ref: '86001223'
nrhp_refs_all:
- '86001223'
name: Warren Investment Company Housing Group
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 656, 674, and 690 Eleventh St.
gers_id: 1ddd3b5c-fa58-4276-ad4d-7f35ff527c70
status: held
publishable: false
held_reason: Three-house ensemble; footprint 89m2 is one house fragment, needs multi-packet/rematch
lon: -123.8316593
lat: 46.1864768
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001223.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001223.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001223
quality:
  verdict: held
  held_reason: Three-house ensemble; footprint 89m2 is one house fragment, needs multi-packet/rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-ensemble-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Three-house ensemble; footprint 89m2 is one house fragment,
    needs multi-packet/rematch | Verdict: held — held confirmed for rematch: Three-house ensemble; footprint
    89m2 is one house fragment, needs multi-packet/rematch'
sculpt: sculpt.py
source_script: pipeline/manual/86001223.py
model_file: models/oregon/clatsop/models-by-gers/1ddd3b5c-fa58-4276-ad4d-7f35ff527c70.gltf
index: models/oregon/clatsop/index.yaml
---

# 86001223 — Warren Investment Company Housing Group

656, 674, and 690 Eleventh St., Astoria, Clatsop County, Oregon.

Status **held** — held: Three-house ensemble; footprint 89m2 is one house fragment, needs multi-packet/rematch. GERS `1ddd3b5c-fa58-4276-ad4d-7f35ff527c70`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86001223.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-ensemble-fragment

## Gaps

- Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade
- Render iteration x3 in REVIEW (incl. independent review); fine ornament as bands/blocks, no photo textures

## Judge / review summary

Review verdicts: Verdict: HELD — Three-house ensemble; footprint 89m2 is one house fragment, needs multi-packet/rematch | Verdict: held — held confirmed for rematch: Three-house ensemble; footprint 89m2 is one house fragment, needs multi-packet/rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86001223 — Warren Investment Company Housing Group, Astoria**

Verdict: HELD — Three-house ensemble; footprint 89m2 is one house fragment, needs multi-packet/rematch

Source: NPS nomination Text `conflation/oregon/cache/86001223-Text.pdf` + Photos `conflation/oregon/cache/86001223-Photos.pdf`. Section 7 read; exterior photos viewed.

Evidence: Sec7+photos: three identical 2st balloon-frame houses c1897 west 11th, clapboard low hip roofs, recessed NW porches Doric columns pedestals bullseye windows, 2st slant bays, corbelled chimneys 1/1 sash; photo row of three

Model: bespoke script `pipeline/manual/86001223.py`, rooted in Overture footprint 89 m2, GERS `1ddd3b5c-fa58-4276-ad4d-7f35ff527c70`, front outward azimuth 271 deg, eave 6.6 m, total 9.4 m, 2 opening row(s). No generic/procedural generator, no photo textures.
Footprint mismatch: footprint-ensemble-fragment.

Iterations: render1 render1 compared with nomination photos/text; largest discrepancy fixed in script (see '# render2 fix' line) and re-rendered as render2 render2.

Gaps: unseen/secondary elevations inferred plain from footprint; fine ornament represented by bands/blocks; colours from nomination materials/photos (B&W where applicable labelled inference in metadata gaps).

Files: packet `models/oregon/by-gers/1ddd3b5c-fa58-4276-ad4d-7f35ff527c70/` (metadata.json + model.gltf only, 86317 bytes, sha256 e3b9cb4e71583045…).

Sculptor pass only (render1/render2); separate reviewer follows. No render3/independent review by sculptor. No manifest/progress updated.

### Independent review (separate agent, did not sculpt)
Verdict: held — held confirmed for rematch: Three-house ensemble; footprint 89m2 is one house fragment, needs multi-packet/rematch
Source checked: Section 7 re-read (cache `conflation/oregon/cache/86001223-Text.pdf`), nomination Text + Photos PDFs, exterior photos viewed, render2 compared with photo/text, render3 viewed after fix.
Largest discrepancy fix: false pediment on low-hip house; removed, added slant-bay + bullseye window + recessed porch emphasis. Held one-of-three fragment confirmed. Regenerated bespoke script (no procedural generator, no photo textures), render3 saved: render3.
Remaining gaps: unseen/secondary elevations inferred plain from footprint; fine ornament as bands/blocks; fan-roof geometry simplifies cross-gables/hip masses where noted in metadata gaps. Footprint mismatch: footprint-ensemble-fragment.
Packet: `models/oregon/by-gers/1ddd3b5c-fa58-4276-ad4d-7f35ff527c70/` metadata.json + model.gltf only (89474 bytes, sha256 58531feaeb7d…). No manifest/sculpt-progress updated, no publishing.
