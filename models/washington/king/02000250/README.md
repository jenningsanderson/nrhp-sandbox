---
nrhp_ref: '02000250'
nrhp_refs_all:
- '02000250'
name: Allen, Horatio and Laura, Farm
state: washington
county: King
county_slug: king
city: Duvall
address: 28704 NE Cherry Valley Rd.
gers_id: fc545f72-59a5-42db-b821-fd45bc2916ca
status: finished
publishable: true
held_reason: null
lon: -121.9490001
lat: 47.7512995
eave_height_m: 2.75
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000250.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000250.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000250
  review: pipeline/manual-review/02000250-REVIEW.md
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
    massing=3.5, materials=4.0, openings=3.5 reviewNote: Sculptor critical self-check; independent review
    not claimed (separate pass).'
sculpt: sculpt.py
source_script: pipeline/manual/02000250.py
model_file: models/washington/king/models-by-gers/fc545f72-59a5-42db-b821-fd45bc2916ca.gltf
index: models/washington/king/index.yaml
---

# 02000250 — Allen, Horatio and Laura, Farm

28704 NE Cherry Valley Rd., Duvall, King County, Washington.

Status **finished**. GERS `fc545f72-59a5-42db-b821-fd45bc2916ca`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000250.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint identification as garage inferred from size/height; farmhouse/barns/milkhouse separate, not modeled
- Open bay interior simplified to dark panel

## Judge / review summary

Review verdicts: Verdict: finished / publishable manual model (sculptor critical self-check; independent review is a separate later pass, not claimed here). judgeSelfCheck: features=3.5, footprint=3.0, massing=3.5, materials=4.0, openings=3.5 reviewNote: Sculptor critical self-check; independent review not claimed (separate pass).
