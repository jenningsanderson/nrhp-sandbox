---
nrhp_ref: '86000681'
nrhp_refs_all:
- '86000681'
name: US Post Office and Courthouse--Great Falls
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 215 First Ave. N
gers_id: 39dfd9dd-ed3d-48ae-a243-6d2342cf4daf
status: finished
publishable: true
held_reason: null
lon: -111.3037744
lat: 47.5069519
eave_height_m: 9.44
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000681.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000681.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000681
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: GERS polygon is one merged L (76.7x61.8m bbox) combining original block,
    1937 west addition and a large north rear/annex arm; heights differ by part. Model subdivides by evidence
    (main 13.6m, west 9.4m, north arm low 5.2m annex) rather than extruding uniformly. Salient steps terrace
    in polygon is wider than salient walls.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000681.py
model_file: models/montana/cascade/models-by-gers/39dfd9dd-ed3d-48ae-a243-6d2342cf4daf.gltf
index: models/montana/cascade/index.yaml
---

# 86000681 — US Post Office and Courthouse--Great Falls

215 First Ave. N, Great Falls, Cascade County, Montana.

Status **finished**. GERS `39dfd9dd-ed3d-48ae-a243-6d2342cf4daf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000681.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three stories in height with a two story addition on its west side (1937)
- projecting central salient
- three segmental-arched entry bays
- round-arched multi-light windows which extend through the second and third floors
- flanking wings are divided into four bays each
- horizontally rusticated brick on the first story

## Footprint mismatch

MAJOR: GERS polygon is one merged L (76.7x61.8m bbox) combining original block, 1937 west addition and a large north rear/annex arm; heights differ by part. Model subdivides by evidence (main 13.6m, west 9.4m, north arm low 5.2m annex) rather than extruding uniformly. Salient steps terrace in polygon is wider than salient walls.

## Gaps

- North-arm annex massing/height/function not described in Section 7; modeled low/plain and flagged, not asserted as historic fabric
- 1967 NE addition sits outside the GERS polygon and is omitted; 1967 NW finned block not separately articulated
- Main parapet 13.6m is a photo-proportion estimate; Overture ML 9.44m matches the 1937 west addition only
- Rear/north fenestration inferred; no rear photo in nomination
- No lettering modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
