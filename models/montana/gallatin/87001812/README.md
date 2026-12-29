---
nrhp_ref: '87001812'
nrhp_refs_all:
- '87001812'
name: Kolble House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 716 S. Black
gers_id: 6e01cd68-e6c1-424d-b6d2-1ed4f06b3181
status: finished
publishable: true
held_reason: null
lon: -111.035354
lat: 45.6713551
eave_height_m: 7.3
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001812.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001812.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001812
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Moderate/provisional (manifest confidence low): footprint is a plain 16.3x7.5m
    E-W rectangle vs text square plan; interpreted as west porch + square main block + east rear addition.
    Rear barn not in footprint/not modelled. Heights eave 5.6m/ridge 8.9m by photo proportion vs lidar
    7.3m (mid-roof) and manifest total 10.87m.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001812.py
model_file: models/montana/gallatin/models-by-gers/6e01cd68-e6c1-424d-b6d2-1ed4f06b3181.gltf
index: models/montana/gallatin/index.yaml
---

# 87001812 — Kolble House

716 S. Black, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `6e01cd68-e6c1-424d-b6d2-1ed4f06b3181`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001812.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- small Queen Anne style house
- most notably the ornate gable screen
- detached, two-story, single family residence has a square plan
- hipped roof front porch supported by turned columns
- one-bay facade is symmetrical and consists of a central front entrance
- large cottage window with transom above

## Footprint mismatch

Moderate/provisional (manifest confidence low): footprint is a plain 16.3x7.5m E-W rectangle vs text square plan; interpreted as west porch + square main block + east rear addition. Rear barn not in footprint/not modelled. Heights eave 5.6m/ridge 8.9m by photo proportion vs lidar 7.3m (mid-roof) and manifest total 10.87m.

## Gaps

- Only west+north visible in photo; south/rear fenestration inferred
- Siding colour unknown from B&W photo (light neutral chosen); roof green per text
- Gable screen abstracted as fan disc + scroll discs, not true spindlework
- Porch railing/columns simplified; cottage window side inferred

## Judge / review summary

_No judge/review summary recorded in index.yaml._
