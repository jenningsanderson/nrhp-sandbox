---
nrhp_ref: 02000249
nrhp_refs_all:
- 02000249
name: Adair, William and Estella, Farm
state: washington
county: King
county_slug: king
city: Carnation
address: 27929 NE 100th St.
gers_id: 03f05b06-bc6d-4410-8c87-bb6d29cea25a
status: finished
publishable: true
held_reason: null
lon: -121.965439
lat: 47.6863503
eave_height_m: 3.6
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000249.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000249.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000249
  review: pipeline/manual-review/02000249-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check;
    independent review is a separate later pass, not claimed here). judgeSelfCheck: features=3.5, footprint=3.0,
    massing=3.5, materials=3.5, openings=3.0 reviewNote: Sculptor critical self-check; independent review
    not claimed (separate pass).'
sculpt: sculpt.py
source_script: pipeline/manual/02000249.py
model_file: models/washington/king/models-by-gers/03f05b06-bc6d-4410-8c87-bb6d29cea25a.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -121.965439
  lat: 47.6863503
  method: footprint-ring-vertex-mean, closing vertex excluded (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 0103000000010000000500000087d052c3c87d5ec0302dea93dcd74740804f62c6ca7d5ec01ef00a8edcd74740b0d3febdca7d5ec0c72c7b12d8d7474081b45abbc87d5ec06e293119d8d7474087d052c3c87d5ec0302dea93dcd74740
  bbox:
  - -121.9655014
  - 47.6862815
  - -121.9653767
  - 47.686419
  index_anchor_offset_m: 0.0
---

# 02000249 — Adair, William and Estella, Farm

27929 NE 100th St., Carnation, King County, Washington.

Status **finished**. GERS `03f05b06-bc6d-4410-8c87-bb6d29cea25a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000249.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint identification as farmhouse (front = long west side) inferred from cluster/size; could be garage building
- Porch recess simplified; colours from B&W photos + materials text

## Judge / review summary

Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check; independent review is a separate later pass, not claimed here). judgeSelfCheck: features=3.5, footprint=3.0, massing=3.5, materials=3.5, openings=3.0 reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).
