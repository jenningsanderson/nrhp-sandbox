---
nrhp_ref: '87001832'
nrhp_refs_all:
- '87001832'
name: Rouse House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 506 E. Babcock
gers_id: 5b6c2866-d781-4b75-b1e0-4e4d57145bfb
status: finished
publishable: true
held_reason: null
lon: -111.02999616
lat: 45.67816364
eave_height_m: 4.3
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001832.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001832.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001832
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
  footprint_mismatch: 'Moderate: footprint is a plain 10.2x8.2m rectangle but house is ell-shaped with
    front porch/balcony and SW sunroom; modeled main block+porch within rectangle, sunroom projecting
    0.85m south of it. Attached c.1980 rear building excluded per nomination (not in footprint as separate
    mass).'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001832.py
model_file: models/montana/gallatin/models-by-gers/5b6c2866-d781-4b75-b1e0-4e4d57145bfb.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.02999616
  lat: 45.67816364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 0103000000010000000500000081502855ecc15bc032642b1ecdd6464088a3062eeac15bc0bbeb110fcdd646402368cc24eac15bc08a75aa7ccfd646401c15ee4becc15bc096ad9a8ccfd6464081502855ecc15bc032642b1ecdd64640
  bbox:
  - -111.0300496
  - 45.6781329
  - -111.029916
  - 45.6782089
  index_anchor_offset_m: 1.31
---

# 87001832 — Rouse House

506 E. Babcock, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `5b6c2866-d781-4b75-b1e0-4e4d57145bfb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001832.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached, one-and-one-half story, brick, single family residence has an ell-shaped plan
- open front porch and open balcony accessed by a pair of second story doors in the cross-gable above
- one-bay facade is symmetrical and consists of a central glasspaned front entrance with transom light above flanked by double hung two-over-two windows
- windows and doors have brick segmental arches above with stone voussoirs and key stones
- inoperable shutters on the bottom windows
- gable roof is covered with pink asphalt shingles and features overhanging eaves

## Footprint mismatch

Moderate: footprint is a plain 10.2x8.2m rectangle but house is ell-shaped with front porch/balcony and SW sunroom; modeled main block+porch within rectangle, sunroom projecting 0.85m south of it. Attached c.1980 rear building excluded per nomination (not in footprint as separate mass).

## Gaps

- Ell plan interpretation inside rectangular footprint; exact ell wing dimensions not in text.
- Side/rear fenestration inferred (only front photo in nomination); segmental arches rendered as shallow arch geometry with keystones, voussoirs simplified.
- Sunroom extends 0.85m south of footprint rectangle.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
