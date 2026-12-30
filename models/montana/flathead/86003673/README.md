---
nrhp_ref: '86003673'
nrhp_refs_all:
- '86003673'
name: Ringleberg, Cornelius, House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 1028 Third Ave. W
gers_id: a16aa998-9cc8-4207-890e-ee262051b5d8
status: finished
publishable: true
held_reason: null
lon: -114.31478526000001
lat: 48.18767738
eave_height_m: 6.34
total_height_m: 11.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003673.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003673.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003673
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
  footprint_mismatch: 'Minor: Overture 19.1x9.6m rotated rectangle fits porch+main+rear-wing depth and
    east primary facade; turret and half-hex bays project ~0.4m beyond its edges. Main/porch/rear-wing
    split along depth is interpretation of text+photos.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86003673.py
model_file: models/montana/flathead/models-by-gers/a16aa998-9cc8-4207-890e-ee262051b5d8.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31478526000001
  lat: 48.18767738
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000114cdaf923945cc0850daa6807184840aa5db81828945cc050e67a36061848400ff8b2a327945cc0638bee6a031848404146408523945cc098b21d9d04184840114cdaf923945cc0850daa6807184840
  bbox:
  - -114.3149473
  - 48.1876043
  - -114.314668
  - 48.1877261
  index_anchor_offset_m: 2.14
---

# 86003673 — Ringleberg, Cornelius, House

1028 Third Ave. W, Kalispell, Flathead County, Montana.

Status **finished**. GERS `a16aa998-9cc8-4207-890e-ee262051b5d8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003673.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 2 1/2 story, wood frame, late Queen Anne style house
- four intersecting gables with a wide, balconied front porch, two story corner turret, and an enclosed back porch
- foundation of argilite rubble stone
- projecting, pedimented side entrance and full width raised porch
- Ionic columns resting on paneled wooden pedestals
- half-hexagonal bay on both the northern and southern facades

## Footprint mismatch

Minor: Overture 19.1x9.6m rotated rectangle fits porch+main+rear-wing depth and east primary facade; turret and half-hex bays project ~0.4m beyond its edges. Main/porch/rear-wing split along depth is interpretation of text+photos.

## Gaps

- Patterned shinglework (octagon/diamond rows) represented by color/banding only, no shingle geometry
- Cross-gable roof planes are overlay approximations at intersections
- Turret/bay projection beyond footprint ~0.4m (see footprintMismatch)
- Heights above eave estimated from photo proportion; eave anchored to Overture ML 6.34m

## Judge / review summary

_No judge/review summary recorded in index.yaml._
