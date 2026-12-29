---
nrhp_ref: '100010118'
nrhp_refs_all:
- '100010118'
name: Alger Theatre
state: oregon
county: Lake
county_slug: lake
city: Lakeview
address: 24 South F Street
gers_id: 4bd46967-fd6b-4779-8860-1dbba51cd3f3
status: finished
publishable: true
held_reason: null
lon: -120.3463115
lat: 42.1890156
eave_height_m: 7.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010118
  review: pipeline/manual-review/100010118-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable (substitute source)**. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100010118.py
model_file: models/oregon/lake/models-by-gers/4bd46967-fd6b-4779-8860-1dbba51cd3f3.gltf
index: models/oregon/lake/index.yaml
---

# 100010118 — Alger Theatre

24 South F Street, Lakeview, Lake County, Oregon.

Status **finished**. GERS `4bd46967-fd6b-4779-8860-1dbba51cd3f3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100010118.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Nomination text/photos unavailable - substitute-source model, recheck when NPS posts file; sign lettering suggested as blocks, no text geometry
- Render1: blade sign edge-on/invisible, blank auditorium wall - azimuth changed to oblique facade view, parapet band added

## Judge / review summary

Review verdicts: Verdict: **publishable (substitute source)**. independentReview: recorded (separate agent)
