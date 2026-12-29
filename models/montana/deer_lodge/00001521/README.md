---
nrhp_ref: '00001521'
nrhp_refs_all:
- '00001521'
name: Collins, James V., House
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 422 West Third St.
gers_id: 6b9629e1-572a-47b7-965a-40a07727aa05
status: finished
publishable: true
held_reason: null
lon: -112.9587411
lat: 46.1294315
eave_height_m: 3.85
total_height_m: 8.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001521.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001521.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001521
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/00001521.py
model_file: models/montana/deer_lodge/models-by-gers/6b9629e1-572a-47b7-965a-40a07727aa05.gltf
index: models/montana/deer_lodge/index.yaml
---

# 00001521 — Collins, James V., House

422 West Third St., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `6b9629e1-572a-47b7-965a-40a07727aa05`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001521.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The 1.5-story, two-bay residence at 422 West Third features a modified L-shaped plan
- home features a hipped roof covered by asphalt shingles
- wood siding cladding the home is varied, ranging from clapboard to imbricated shingles
- Projecting from the southwest corner of this wing is a 1-story, circular tower
- tower displays a conical-shaped roof and an original cast iron ball and finial
- porch has a flat roof and a replaced brick base. Paired classical columns on wood pedestals adorn the porch

## Gaps

- ML rectangle 11.2x15.4m vs modified-L plan: tower/porch/bays/rear porch project beyond ML edges per text+photos.
- Heights photo-ratio, ML 3.85m superseded; palette from B/W photos; shingle pattern simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
