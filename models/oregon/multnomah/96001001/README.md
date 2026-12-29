---
nrhp_ref: '96001001'
nrhp_refs_all:
- '96001001'
name: Northwestern National Bank Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 621 Morrison St., SW
gers_id: 6e625bf1-e917-4f3d-a263-506353b334ce
status: held
publishable: false
held_reason: Footprint 1445m2 bbox 66.4x43m vs nomination 60x200ft=1115m2 and 60ft (18.3m) deep; footprint
  depth >2x documented, merges rear block buildings, needs rematch/splitting (independent review demotion)
lon: -122.6790242
lat: 45.5193776
eave_height_m: 62.0
total_height_m: 65.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001001.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001001.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001001
  review: pipeline/manual-review/96001001-REVIEW.md
quality:
  verdict: held
  held_reason: Footprint 1445m2 bbox 66.4x43m vs nomination 60x200ft=1115m2 and 60ft (18.3m) deep; footprint
    depth >2x documented, merges rear block buildings, needs rematch/splitting (independent review demotion)
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/96001001.py
model_file: models/oregon/multnomah/models-by-gers/6e625bf1-e917-4f3d-a263-506353b334ce.gltf
index: models/oregon/multnomah/index.yaml
---

# 96001001 — Northwestern National Bank Building

621 Morrison St., SW, Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 1445m2 bbox 66.4x43m vs nomination 60x200ft=1115m2 and 60ft (18.3m) deep; footprint depth >2x documented, merges rear block buildings, needs rematch/splitting (independent review demotion). GERS `6e625bf1-e917-4f3d-a263-506353b334ce`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001001.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held
