---
nrhp_ref: '94000912'
nrhp_refs_all:
- '94000912'
name: Scandinavian Methodist Church
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 203 Fifth Ave. W.
gers_id: 44d5ef19-ce69-4511-a2a7-1cce606e7575
status: finished
publishable: true
held_reason: null
lon: -114.32003672
lat: 48.19538374
eave_height_m: 5.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000912.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000912.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000912
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: OSM footprint 14.35x7.28m is the main block rectangle only; evidence T-plan cross
    wing protrudes ~1.7m north and south beyond it at the west end. Sculpted evidence form; footprint
    does not capture the T.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000912.py
model_file: models/montana/flathead/models-by-gers/44d5ef19-ce69-4511-a2a7-1cce606e7575.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.32003672
  lat: 48.19538374
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000212eef607a945cc0527c21890319484055c2137a7d945cc02eeef5a402194840deedd5227d945cc0c4fbbb8800194840aa59b1097a945cc053ca106c01194840212eef607a945cc0527c218903194840
  bbox:
  - -114.3201585
  - 48.1953288
  - -114.3199486
  - 48.1954204
  index_anchor_offset_m: 1.61
---

# 94000912 — Scandinavian Methodist Church

203 Fifth Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `44d5ef19-ce69-4511-a2a7-1cce606e7575`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000912.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story wood frame structure
- siding of the T-shaped building is clapboard, with diamond and fishscale wood shingles in the gable ends
- wide eaves are supported by exposed rafters
- main part of the building has a gabled roof covered with wood shingles; the north wing is covered with composition shingles
- steeple was originally located in the northwest corner of the church; it was removed some time after 1955
- one-over-one-light double-hung wooden windows with pointed transoms

## Footprint mismatch

OSM footprint 14.35x7.28m is the main block rectangle only; evidence T-plan cross wing protrudes ~1.7m north and south beyond it at the west end. Sculpted evidence form; footprint does not capture the T.

## Gaps

- Steeple removed after 1955 - not modeled, per nomination/photo state.
- Cross-wing protrusion depth and T split inferred from photos; OSM footprint is main rectangle only.
- West-wall window/entrance placement inferred; caption compass directions vs footprint axis ambiguous, south/north photo compositions followed.
- Eave 3.7m/ridge 7.3m/chimney 8.0m by photo proportion; manifest area-default 5.0/6.84m not used.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
