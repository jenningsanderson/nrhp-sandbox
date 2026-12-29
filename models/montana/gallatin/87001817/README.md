---
nrhp_ref: '87001817'
nrhp_refs_all:
- '87001817'
name: Hamill Apartments
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 427 E. Main
gers_id: a3ceb93a-0ba2-4a50-bd7c-ed2cf519ea63
status: finished
publishable: true
held_reason: null
lon: -111.031297
lat: 45.679672
eave_height_m: 10.9
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001817.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001817.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001817
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: footprint front edge is straight; projecting central bay (0.9m south per
    text/photo) extends beyond it. Rear NW notch modeled as traced. Join is provisional/low-confidence
    in manifest.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001817.py
model_file: models/montana/gallatin/models-by-gers/a3ceb93a-0ba2-4a50-bd7c-ed2cf519ea63.gltf
index: models/montana/gallatin/index.yaml
---

# 87001817 — Hamill Apartments

427 E. Main, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `a3ceb93a-0ba2-4a50-bd7c-ed2cf519ea63`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001817.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-and-one-half story, Art Deco style, multi-family residence has a full daylight basement
- projecting central bay two stories high marking the main entrance
- Two Art Deco light fixtures are set in the concrete to either side of the main entrance
- three-bay facade is symmetrical
- Windows are six-over-six double hung units
- central metal door has a single light and a Chevron-patterned grill that is repeated in the transom

## Footprint mismatch

Minor: footprint front edge is straight; projecting central bay (0.9m south per text/photo) extends beyond it. Rear NW notch modeled as traced. Join is provisional/low-confidence in manifest.

## Gaps

- Central bay projection 0.9m south not in straight footprint front edge
- Manifest join confidence low/provisional (footprint named Hamill, lidar height 10.9)
- Side/rear fenestration inferred regular apartment bays (unseen in single front photo)
- Left front bay partly treed in photo; symmetry per text
- Griffin lettering represented as band, not letter geometry

## Judge / review summary

_No judge/review summary recorded in index.yaml._
