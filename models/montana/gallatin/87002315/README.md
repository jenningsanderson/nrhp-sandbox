---
nrhp_ref: '87002315'
nrhp_refs_all:
- '87002315'
name: House at 714 North Tracy
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 714 N. Tracy
gers_id: a03ef25d-28d6-4863-b5fc-ed4056ce5ccb
status: finished
publishable: true
held_reason: null
lon: -111.03701482
lat: 45.68715338
eave_height_m: 4.69
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002315
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87002315.py
model_file: models/montana/gallatin/models-by-gers/a03ef25d-28d6-4863-b5fc-ed4056ce5ccb.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03701482
  lat: 45.68715338
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 010300000001000000050000007cd5ca845fc25bc02ad890c9f3d74640fae879dc5cc25bc0ee1b04c2f3d74640714a8ad95cc25bc03bc780ecf5d7464028d76f815fc25bc076830df4f5d746407cd5ca845fc25bc02ad890c9f3d74640
  bbox:
  - -111.03708
  - 45.6871264
  - -111.0369171
  - 45.6871934
  index_anchor_offset_m: 1.46
---

# 87002315 — House at 714 North Tracy

714 N. Tracy, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `a03ef25d-28d6-4863-b5fc-ed4056ce5ccb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002315.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, single family, Greek Revival residence
- rectangular plan with a flat roof over the entranceway
- offset 4-paneled front door with a tripart glass transom and sidelights
- double hung windows are of a six-over-six sash arrangement
- frame construction is finished in shiplap siding with corner boards
- gable roof is covered with brown asbestos shingles and features returning boxed eaves

## Gaps

- Photo caption says looking NW but lit south side/door position read as camera SW looking NE; door placed in south front bay per photo, handedness flagged
- Text says one-bay facade and one central stovepipe; photo shows door plus two window bays and two ridge pipes -- photo followed
- North/rear fenestration inferred except five small north casements from text
- Overture ML height 4.69m below two-story eave; eave/ridge by photo proportion
- Shed outbuilding (non-contributing) not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
