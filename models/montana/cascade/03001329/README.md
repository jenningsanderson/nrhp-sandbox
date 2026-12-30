---
nrhp_ref: 03001329
nrhp_refs_all:
- 03001329
name: First United Methodist Church Parsonage
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 113 Sixth St. N
gers_id: f3b1ecb1-4997-484c-baec-d8a6fc87ba61
status: finished
publishable: true
held_reason: null
lon: -111.29683724545454
lat: 47.507187200000004
eave_height_m: 8.95
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001329
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/03001329.py
model_file: models/montana/cascade/models-by-gers/f3b1ecb1-4997-484c-baec-d8a6fc87ba61.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -111.29683724545454
  lat: 47.507187200000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000b0000001ee8fc6f00d35bc0db25602aecc047401ee8fc6f00d35bc053be56f8e9c04740a1140896fed25bc08242f3efe9c04740a1140896fed25bc0ff2f8d15ebc04740ba707bddfdd25bc0ff2f8d15ebc04740a22eade1fdd25bc0c0dcddb9e6c0474080c05ebcfad25bc0ef607ab1e6c04740c786c9affad25bc0021d9c3ef1c047408cbf48c304d35bc07390c657f1c04740757d7ac704d35bc0aba1c332ecc047401ee8fc6f00d35bc0db25602aecc04740
  bbox:
  - -111.2971667
  - 47.5070402
  - -111.2965507
  - 47.5073652
  index_anchor_offset_m: 8.3
---

# 03001329 — First United Methodist Church Parsonage

113 Sixth St. N, Great Falls, Cascade County, Montana.

Status **finished**. GERS `f3b1ecb1-4997-484c-baec-d8a6fc87ba61`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03001329.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- classic American Four-square design, featuring an asphalt-shingle, pyramidal roof with large gabled dormers protruding from each slope
- frame, two and a half story building rests on a cut stone and cinderblock foundation, with a cut stone water table
- roof features a corbelled, boxed eave
- Large gabled dormers appear on the west, north and south slopes. Within each dormer is a pair of wood-frame, one-over-one light double-hung windows
- original brick chimney protrudes from the south slope of the roof
- exterior walls of the residence are veneered with common-bond brick at the first story level, and wood shingle at the second story and on the dormers

## Gaps

- FOOTPRINT MISMATCH (major): OSM footprint 46.3x35.9 m merges church complex; parsonage sculpted only on SW sub-block (x-7..1.5, y-11.15..-3.7) + SE rear entry. Adjacent church/wing mass omitted; coordinator should re-match/split footprint.
- East slope dormer: text says dormers each slope then lists west/north/south; photos p.5 show no east dormer (balcony over rear entry instead) — modeled without, flagged.
- Heights inferred from photo proportions; ML 8.95 m treated as mid-roof. Light-painted shingle 2nd story from B/W photos; original shingle color unknown.
- Quoins, corbelled eave, gable returns simplified; awning windows shown as small square lights per text/photos.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
