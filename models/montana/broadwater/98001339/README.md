---
nrhp_ref: '98001339'
nrhp_refs_all:
- '98001339'
name: St. Joseph's Catholic Mission Church
state: montana
county: Broadwater
county_slug: broadwater
city: Townsend
address: 3497 MT 284
gers_id: d7eee485-0bf3-4e78-bba7-dd740aa965c2
status: finished
publishable: true
held_reason: null
lon: -111.44938216666667
lat: 46.40895508888889
eave_height_m: 5.0
total_height_m: 13.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001339.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001339.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001339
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
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98001339.py
model_file: models/montana/broadwater/models-by-gers/d7eee485-0bf3-4e78-bba7-dd740aa965c2.gltf
index: models/montana/broadwater/index.yaml
anchor:
  lon: -111.44938216666667
  lat: 46.40895508888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000621635f3bfdc5bc04fc532a2593447401f5db6e7c3dc5bc0c63d4cb159344740319a95edc3dc5bc03ea2f8e758344740bfc7aa52c4dc5bc03ea2f8e75834474019e2fd5dc4dc5bc032569bff57344740d77f42e2c3dc5bc06e12280758344740d77f42e2c3dc5bc01b5c84735734474009fce1e7bfdc5bc02794748357344740621635f3bfdc5bc04fc532a259344740
  bbox:
  - -111.4494853
  - 46.4089188
  - -111.449213
  - 46.4089872
  index_anchor_offset_m: 2.6
---

# 98001339 — St. Joseph's Catholic Mission Church

3497 MT 284, Townsend, Broadwater County, Montana.

Status **finished**. GERS `d7eee485-0bf3-4e78-bba7-dd740aa965c2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001339.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- constructed St. Joseph's Catholic Mission Church in 1876
- moved the church 2.5 miles due east in 1952
- rectangular, wood frame building imposing in its simplicity
- Before the addition of the belfry and steeple in 1902
- Six inch wide weather boarding (not beveled) laid with a 5-inch exposure covers the building's unsheathed frame
- The siding butts into comer boards and fascia boards on the sides, and rake moldings in the gable ends

## Gaps

- 1891 photo p.1 predates 1902 vestibule/belfry/steeple (cross only at gable peak): photo-synthesis 'disagree' is temporal, not a mismatch. Modeled with 1902 tower as in 1951/1953/1998 photos and text.
- Footprint merges east sacristy into the main rectangle (no east projection); sacristy sculpted as lower shed-roof annex within the eastern footprint extents, nave gable shortened accordingly - flagged.
- No Overture height; eave/ridge/belfry/steeple heights inferred from photo proportions. White siding + dark shingles from B/W photos (weathered unpainted in 1998 views; modeled painted white as 1950s views).
- Side window count 3 per side from photos; exact spacing inferred. Amber/red glazing represented by dark accent glass (no photo textures).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
