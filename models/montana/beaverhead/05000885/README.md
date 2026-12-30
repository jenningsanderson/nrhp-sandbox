---
nrhp_ref: 05000885
nrhp_refs_all:
- 05000885
name: Hecla House
state: montana
county: Beaverhead
county_slug: beaverhead
city: Melrose
address: 'Approx. 11 mi. W of Glendale on Trapper Creek Rd. #188'
gers_id: 607c677b-aea8-4ce2-a596-be708335e1cb
status: finished
publishable: true
held_reason: null
lon: -112.92973080000002
lat: 45.6034412
eave_height_m: 5.0
total_height_m: 6.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000885.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000885.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000885
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Major: Overture ML footprint 11.1x8.0m contradicts nomination dimensions 18x28ft
    (5.49x8.53m); model built to text dimensions centered on footprint centroid, footprint not followed.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/05000885.py
model_file: models/montana/beaverhead/models-by-gers/607c677b-aea8-4ce2-a596-be708335e1cb.gltf
index: models/montana/beaverhead/index.yaml
anchor:
  lon: -112.92973080000002
  lat: 45.6034412
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000427c60c77f3b5cc0fe0e45813ecd46400bd3f71a823b5cc0fe0e45813ecd46400bd3f71a823b5cc0643c4a253ccd4640427c60c77f3b5cc0643c4a253ccd4640427c60c77f3b5cc0fe0e45813ecd4640
  bbox:
  - -112.929816
  - 45.603398
  - -112.929674
  - 45.60347
  index_anchor_offset_m: 1.36
---

# 05000885 — Hecla House

Approx. 11 mi. W of Glendale on Trapper Creek Rd. #188, Melrose, Beaverhead County, Montana.

Status **finished**. GERS `607c677b-aea8-4ce2-a596-be708335e1cb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000885.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- measuring 18 feet by 28 feet, is a one-story rectangular log building with a side-gable roof
- constructed on a dry-laid fieldstone foundation
- squared logs feature dovetail notching and daub chinking
- interior fieldstone chimney pierces the ridgeline just off-center to the east
- Vertical log posts are located near the center of the south (front) and north (rear) elevations
- doors and windows have been removed, and the openings are trimmed with narrow milled lumber

## Footprint mismatch

Major: Overture ML footprint 11.1x8.0m contradicts nomination dimensions 18x28ft (5.49x8.53m); model built to text dimensions centered on footprint centroid, footprint not followed.

## Gaps

- Removed entrance shed roof and west lean-to not modeled (gone at nomination)
- Log/chink colors estimated from B&W photos
- Eave/ridge heights by photo proportion, no dimensions in text

## Judge / review summary

_No judge/review summary recorded in index.yaml._
