---
nrhp_ref: '94000898'
nrhp_refs_all:
- '94000898'
name: Kalispell Monumental Company
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 7 First Ave. E.
gers_id: f40cc9d4-2f8e-4bd1-8e2e-b9e65ca251b8
status: finished
publishable: true
held_reason: null
lon: -114.31170234285715
lat: 48.19870438571429
eave_height_m: 4.65
total_height_m: 5.98
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000898.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000898.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000898
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: footprint polygon has extra SW lobe (western 15.6m extends 7.6m farther
    south; west edge 22.7m). West facade photo proportion is ~15m, matching 15.07m rear edge; lobe treated
    as merged neighbour/addition south of south arched wall and excluded. Sculpted evidence rectangle
    43.42x15.07m along north edge.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000898.py
model_file: models/montana/flathead/models-by-gers/f40cc9d4-2f8e-4bd1-8e2e-b9e65ca251b8.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31170234285715
  lat: 48.19870438571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/flathead-churn/phase1.json
  footprint_wkb_hex: 01030000000100000007000000982a6222ef935cc030c676ad731948407bc44373f8935cc0a94a00a370194840e77dd23ff7935cc05f0d501a6a19484018c9c3e7f3935cc0f941a7316b1948409bd5f14ef4935cc081a9b0636d19484086f01e56ee935cc06ef0cf566f194840982a6222ef935cc030c676ad73194840
  bbox:
  - -114.3120392
  - 48.1985505
  - -114.3114219
  - 48.1988427
  index_anchor_offset_m: 8.33
---

# 94000898 — Kalispell Monumental Company

7 First Ave. E., Kalispell, Flathead County, Montana.

Status **finished**. GERS `f40cc9d4-2f8e-4bd1-8e2e-b9e65ca251b8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000898.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The one-story brick building has finish brick on the west elevation
- every 5th course of brick is recessed
- There is decorative corbeling just below the cornice
- The windows on the south are slightly arched and have a 3-course arch in brick and brick sills
- The parapet has concrete coping and battlements with brick pilasters below them
- commercial glazing along the north and west elevations have been infilled with modern materials, although the original openings remain intact

## Footprint mismatch

MAJOR: footprint polygon has extra SW lobe (western 15.6m extends 7.6m farther south; west edge 22.7m). West facade photo proportion is ~15m, matching 15.07m rear edge; lobe treated as merged neighbour/addition south of south arched wall and excluded. Sculpted evidence rectangle 43.42x15.07m along north edge.

## Gaps

- Parapet 5.35m by photo proportion; Overture ML 4.65m rejected as low for tall storefront (flagged).
- North entry bay position from photo p.11; infill panel colors approximated.
- Recessed every-5th-course brickwork represented by brick texture only, not geometry.
- Sign panels blank (no lettering) per directive.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
