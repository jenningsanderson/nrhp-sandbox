---
nrhp_ref: 03001299
nrhp_refs_all:
- 03001299
name: Shore, Thomas and Beulah, House
state: montana
county: Custer
county_slug: custer
city: Miles City
address: 602 S. Strevell Ave.
gers_id: 8284c81f-307b-4778-929b-dc14030a3113
status: finished
publishable: true
held_reason: null
lon: -105.83247646
lat: 46.40335852
eave_height_m: 2.72
total_height_m: 7.3999999999999995
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001299.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001299.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001299
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/03001299.py
model_file: models/montana/custer/models-by-gers/8284c81f-307b-4778-929b-dc14030a3113.gltf
index: models/montana/custer/index.yaml
anchor:
  lon: -105.83247646
  lat: 46.40335852
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000891e42a646755ac02a3520e7a233474070ed444948755ac04177eee2a23347409450fa4248755ac09d4429c69e334740ac81f79f46755ac01ac231cb9e334740891e42a646755ac02a3520e7a2334740
  bbox:
  - -105.832537
  - 46.4032829
  - -105.8324356
  - 46.4034089
  index_anchor_offset_m: 1.58
---

# 03001299 — Shore, Thomas and Beulah, House

602 S. Strevell Ave., Miles City, Custer County, Montana.

Status **finished**. GERS `8284c81f-307b-4778-929b-dc14030a3113`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03001299.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- residence is a 1 1/2-story building constructed in the Bungalow style. It is oriented east and west and faces west onto Strevell Avenue
- hipped roof covers a rectangular plan
- interior brick chimney with a corbelled cap
- raised concrete foundation with a daylight basement
- walls of the dwelling are sheathed in clapboard siding with a wood water table
- overhanging eaves are flared and supported by exposed rafters with decorative scrolled ends

## Gaps

- FOOTPRINT MISMATCH: matched Overture/OSM w1415928058 polygon 7.78x13.93 m, long axis N-S, class garage, ML height 2.72 m; documented house oriented E-W facing west with long north/south elevations (photo p.11 south: triple+entry+single+east-porch triple). Model built in documented orientation using footprint dimensions transposed (13.93 E-W incl. front/east porches x 7.78 N-S), centered at origin; must not be map-placed on matched polygon/centroid until coordinator rematches (polygon may be the detached garage).
- No dimensions/heights in text; eave 3.85 m, ridge 6.55 m, porch/main/east-porch split inferred from 1.5 stories, 5 porch steps and photo proportions.
- Wall color white/cream from B/W photos (clapboard, no color in text); shutters dark as photographed; asphalt roof dark gray.
- Scrolled rafter ends, dormer clipped pane corners and X-bracing simplified as geometry; shed and garage (separate contributing buildings) not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
