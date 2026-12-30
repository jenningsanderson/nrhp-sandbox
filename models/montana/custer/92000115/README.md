---
nrhp_ref: '92000115'
nrhp_refs_all:
- '92000115'
name: Ursuline Convent of the Sacred Heart
state: montana
county: Custer
county_slug: custer
city: Miles City
address: 1411 Leighton Blvd.
gers_id: e0a5521c-d3fe-4a8e-a72b-77213ce6666b
status: finished
publishable: true
held_reason: null
lon: -105.84277212222223
lat: 46.41216022222222
eave_height_m: 7.33
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000115.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000115.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000115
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
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92000115.py
model_file: models/montana/custer/models-by-gers/e0a5521c-d3fe-4a8e-a72b-77213ce6666b.gltf
index: models/montana/custer/index.yaml
anchor:
  lon: -105.84277212222223
  lat: 46.41216022222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000090000008db38e4fed755ac0b9d62835c5344740f596bc4bf3755ac00cd58338c534474054b6fe4cf3755ac05651723dc03447401fee8f9cf1755ac02dd2c43bc03447401fee8f9cf1755ac0aa0d4e44bf3447409e184806ef755ac0808ea042bf3447409e184806ef755ac0dfd8582ec0344740ecd2d050ed755ac04a19822dc03447408db38e4fed755ac0b9d62835c5344740
  bbox:
  - -105.8429749
  - 46.4120868
  - -105.8426093
  - 46.4122687
  index_anchor_offset_m: 3.88
---

# 92000115 — Ursuline Convent of the Sacred Heart

1411 Leighton Blvd., Miles City, Custer County, Montana.

Status **finished**. GERS `e0a5521c-d3fe-4a8e-a72b-77213ce6666b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000115.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- imposing three story building constructed of brick and stone
- basically rectangular in massing and is capped by a gently-pitched hipped roof
- raised, battered foundation of rock-faced sandstone
- pavilion rises to a full 2 story height, capped by a triangular pediment which is supported by four tall Ionic columns
- main entrance is recessed under a round-arched opening
- On the west elevation, a round, central tower projects from the wall

## Gaps

- Round west tower and round east porch are simplified out of OSM polygon; added from text+photos, positions/sizes inferred from elevations.
- Eave/ridge/tower heights inferred; Overture ML 7.33m judged low for raised basement + two main floors + cornice.
- Pink column paint represented by cream trim material (4-material palette); pediment cross/oxeye already removed at nomination, sash modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
