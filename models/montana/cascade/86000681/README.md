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
lon: -111.30362878235294
lat: 47.506829988235296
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
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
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
anchor:
  lon: -111.30362878235294
  lat: 47.506829988235296
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000011000000dc6223b575d35bc0903e9c76e7c047403aaddba076d35bc0b9bd4978e7c04740f3e670ad76d35bc0d8d9eb38d9c04740024e4a9c70d35bc0dededa2ed9c04740970d219d70d35bc09d37047dd8c04740217365506dd35bc08bfa2477d8c04740b6323c516dd35bc0e5e90198d7c047403bdb487e69d35bc0d3ac2292d7c04740717bdd7d69d35bc079bd4571d8c04740905bddfb65d35bc06880666bd8c04740ea5e27f565d35bc0cfa2772ae0c0474052a115736bd35bc034deb133e0c047407604cb6c6bd35bc0ef46d565e7c0474004183b866cd35bc0ad855968e7c04740103922846cd35bc07c0ff2d5e9c04740e8830ab375d35bc0f3870be5e9c04740dc6223b575d35bc0903e9c76e7c04740
  bbox:
  - -111.3041185
  - 47.5065787
  - -111.303098
  - 47.5071379
  index_anchor_offset_m: 17.36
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
