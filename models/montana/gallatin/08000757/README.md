---
nrhp_ref: 08000757
nrhp_refs_all:
- 08000757
name: Stateler Memorial Methodist Church
state: montana
county: Gallatin
county_slug: gallatin
city: Willow Creek
address: 303 Main St.
gers_id: 9bf55aeb-df42-48f4-b266-019b8790243e
status: finished
publishable: true
held_reason: null
lon: -111.64524868571428
lat: 45.82551454285714
eave_height_m: 6.06
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000757.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000757.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000757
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
  footprint_mismatch: ML footprint ~17.1x13.5m with NE recess matches set-back NE tower described in text;
    main walls follow it, tower block x2.8-6.6/y3.0-6.87 is interpretation within the recess. No major
    mismatch, but ML outline precision unverified without photos.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/08000757.py
model_file: models/montana/gallatin/models-by-gers/9bf55aeb-df42-48f4-b266-019b8790243e.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.64524868571428
  lat: 45.82551454285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000002d9622f94ae95bc08bdc781cabe94640b63412fc4ae95bc0deee40f8abe94640c06092254ee95bc0c07971e2abe94640a807bb174ee95bc0696e2af7a7e94640454eba884ae95bc045227e0fa8e94640d408a2934ae95bc0491bfd1eabe946402d9622f94ae95bc08bdc781cabe94640
  bbox:
  - -111.6453947
  - 45.8254384
  - -111.6451742
  - 45.8255606
  index_anchor_offset_m: 4.03
---

# 08000757 — Stateler Memorial Methodist Church

303 Main St., Willow Creek, Gallatin County, Montana.

Status **finished**. GERS `9bf55aeb-df42-48f4-b266-019b8790243e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08000757.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- raised one-story building of modified square massing, with a cross-table roof and a corner bell tower
- gable roof is moderately pitched with exposed eaves supported by projecting rafter ends
- walls are constructed of smooth-faced concrete block
- Rusticated concrete block quoins and courses at the floor and gable levels
- sturdy, square Norman tower, complete with castellated parapet, anchors the building at the northeast corner
- The main fa?ade looks east. A large Gothic window is centered under the front-facing gable

## Footprint mismatch

ML footprint ~17.1x13.5m with NE recess matches set-back NE tower described in text; main walls follow it, tower block x2.8-6.6/y3.0-6.87 is interpretation within the recess. No major mismatch, but ML outline precision unverified without photos.

## Gaps

- TEXT ONLY: Photos PDF p.1 is NPS not-digitized placeholder
- Ridge 9.2m/tower 11.0m estimated; manifest total 12.39m not retained as no source supports it
- Cross-gable roof modeled as intersecting gable planes; valley flashing/geometry simplified
- Stained-glass cross/flower transom detail simplified; iron handrails omitted

## Judge / review summary

_No judge/review summary recorded in index.yaml._
