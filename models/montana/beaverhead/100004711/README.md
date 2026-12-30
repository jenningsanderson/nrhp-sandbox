---
nrhp_ref: '100004711'
nrhp_refs_all:
- '100004711'
name: Andrus Hotel
state: montana
county: Beaverhead
county_slug: beaverhead
city: Dillon
address: 45 E. Glendale St.
gers_id: 7036c83d-7bfa-4988-9bf5-0e9fdb854461
status: finished
publishable: true
held_reason: null
lon: -112.63758588
lat: 45.2166985
eave_height_m: 8.48
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004711.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004711.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004711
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
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100004711.py
model_file: models/montana/beaverhead/models-by-gers/7036c83d-7bfa-4988-9bf5-0e9fdb854461.gltf
index: models/montana/beaverhead/index.yaml
anchor:
  lon: -112.63758588
  lat: 45.2166985
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000500000065f217c4d1285cc0e773ee76bd9b46408c0eed08cc285cc055e69c8eb69b4640ed2296dec8285cc0c4d155babb9b4640fca65599ce285cc025db0aabc29b464065f217c4d1285cc0e773ee76bd9b4640
  bbox:
  - -112.6378031
  - 45.2165087
  - -112.6372601
  - 45.2168783
  index_anchor_offset_m: 4.31
---

# 100004711 — Andrus Hotel

45 E. Glendale St., Dillon, Beaverhead County, Montana.

Status **finished**. GERS `7036c83d-7bfa-4988-9bf5-0e9fdb854461`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100004711.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three-story two-part commercial block
- flat roof and a rectangular footprint
- rectangular, 115 x 75-foot footprint
- blond brick veneer and decorative brickwork on its two primary street-facing elevations
- secondary north and east elevations display their original concrete exterior
- raised red brick, vertically-oriented panels span the second and third floors

## Gaps

- Photos PDF returned a 150x90 PNG placeholder (not digitized photo set); nomination photos embedded in Text PDF pp.38-48 were viewed instead and are the photo evidence.
- Cornice/parapet heights by photo proportion; Overture ML 8.48m rejected as too low for 3 stories+parapet (flagged).
- Nameplate lettering, herringbone brickwork and blade-sign lettering not modelled as text.
- Secondary-elevation window counts from text, exact positions inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
