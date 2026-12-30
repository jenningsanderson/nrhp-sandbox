---
nrhp_ref: '92001771'
nrhp_refs_all:
- '92001771'
name: Schroeder Hospital
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 502 Fifth Ave. S.
gers_id: fa145e94-91ef-4a0c-809b-a01b49aaa6c4
status: finished
publishable: true
held_reason: null
lon: -109.4254832
lat: 47.062545
eave_height_m: 3.19
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001771.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001771.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001771
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: true
  footprint_mismatch: Overture polygon is a 15.9x9.3m rectangle; house is T-shaped within that envelope
    (projecting north leg + recessed porch/rear block), so envelope corners are empty in model. Bay/porch
    kept inside envelope.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001771.py
model_file: models/montana/fergus/models-by-gers/fa145e94-91ef-4a0c-809b-a01b49aaa6c4.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.4254832
  lat: 47.062545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000ac36ffaf3a5b5bc0b7b75b92038847409f3a56293d5b5bc083de1b4300884740a06ea0c03b5b5bc07e552e54fe87474095287b4b395b5bc0b22e6ea301884740ac36ffaf3a5b5bc0b7b75b9203884740
  bbox:
  - -109.425608
  - 47.062449
  - -109.425372
  - 47.062609
  index_anchor_offset_m: 1.84
---

# 92001771 — Schroeder Hospital

502 Fifth Ave. S., Lewistown, Fergus County, Montana.

Status **finished**. GERS `fa145e94-91ef-4a0c-809b-a01b49aaa6c4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001771.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, T-shaped in plan, and has a steep gable roof with equal height ridges
- projecting bay window is centered on the first floor of the projection
- entrance is in the re-entrant corner of the T and is sheltered by a one-story hipped porch roof
- penteave occurs in the gable ends; it is interrupted by a pair of inset, wood, double-hung 1-over-1 windows on the street elevation
- large fixed window with a stained glass transom
- walls, too, are composed of sandstone except for the wood shingling that has been used under the gable ends

## Footprint mismatch

Overture polygon is a 15.9x9.3m rectangle; house is T-shaped within that envelope (projecting north leg + recessed porch/rear block), so envelope corners are empty in model. Bay/porch kept inside envelope.

## Gaps

- T-plan split inside rectangular footprint is interpretation of text+2 tree-obscured photos
- Rear frame addition and frame garage (non-historic, photo p.3) not modeled
- Recessed street-wall and rear window counts inferred, not documented
- Stained-glass transom rendered as glazed band, no color/pattern
- Heights estimated; Overture ML 3.19m rejected as not a 2-story eave

## Judge / review summary

_No judge/review summary recorded in index.yaml._
